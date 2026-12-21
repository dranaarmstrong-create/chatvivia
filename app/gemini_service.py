"""Google Gemini Interactions API service with privacy-first store=False & Demo Mode fallback."""

import logging
from typing import List, Optional

from app.config import Settings
from app.guardrails import SYSTEM_INSTRUCTION, enforce_non_diagnostic_guardrails
from app.i18n import get_language_meta, get_translation
from app.knowledge_base import KnowledgeEntry, format_knowledge_for_prompt
from app.models import ChatMessage, IntakeProfile, RiskAssessment

logger = logging.getLogger(__name__)


class GeminiService:
    """Wraps google-genai Interactions API with stateless privacy (store=False) and offline demo fallback."""

    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self._client = None
        if not settings.is_demo_mode:
            try:
                from google import genai  # type: ignore

                self._client = genai.Client(api_key=settings.gemini_api_key)
            except Exception as exc:  # pragma: no cover - defensive init
                logger.warning("Failed to initialize google-genai client; falling back to demo mode: %s", exc)
                self._client = None

    @property
    def active_mode(self) -> str:
        return "gemini" if self._client is not None else "demo"

    def _build_prompt(
        self,
        user_message: str,
        history: List[ChatMessage],
        profile: IntakeProfile,
        risk: Optional[RiskAssessment],
        kb_entries: List[KnowledgeEntry],
        extra_guidance: str = "",
    ) -> str:
        sections: List[str] = []

        # Profile context
        profile_lines = []
        if profile.age is not None:
            profile_lines.append(f"- Age: {profile.age} ({profile.age_group})")
        if profile.family_history:
            profile_lines.append(f"- Family history signals: {', '.join(profile.family_history)}")
        elif profile.family_history_raw:
            profile_lines.append(f"- Family history note: {profile.family_history_raw}")
        if profile.reproductive_history_raw:
            profile_lines.append(f"- Menstrual/reproductive note: {profile.reproductive_history_raw}")
        if profile.lifestyle_factors:
            profile_lines.append(f"- Lifestyle signals: {', '.join(profile.lifestyle_factors)}")
        if profile.symptoms:
            profile_lines.append(f"- Reported symptoms: {', '.join(profile.symptoms)}")
        elif profile.symptoms_raw:
            profile_lines.append(f"- Symptom note: {profile.symptoms_raw}")

        if profile_lines:
            sections.append("## User Awareness Profile\n" + "\n".join(profile_lines))

        if risk is not None:
            sections.append(
                f"## Deterministic Risk Awareness Signal\n"
                f"- Tier: {risk.tier.value.upper()} ({risk.headline})\n"
                f"- Summary: {risk.summary}\n"
                f"- Triggered indicators: {', '.join(risk.triggered_indicators) or 'None'}\n"
                f"- Screening recommendations: {'; '.join(risk.screening_recommendations)}"
            )

        kb_text = format_knowledge_for_prompt(kb_entries)
        if kb_text:
            sections.append(f"## Curated Public-Health Knowledge Base\n{kb_text}")

        if extra_guidance:
            sections.append(f"## Response Focus\n{extra_guidance}")

        # Include last 8 turns for continuity while keeping store=False on Gemini servers
        recent = history[-8:]
        if recent:
            transcript = "\n".join(
                f"{'User' if msg.role == 'user' else 'Assistant'}: {msg.content}"
                for msg in recent
            )
            sections.append(f"## Recent Conversation\n{transcript}")

        sections.append(f"## Latest User Message\n{user_message}")
        return "\n\n".join(sections)

    def generate_reply(
        self,
        user_message: str,
        history: List[ChatMessage],
        profile: IntakeProfile,
        risk: Optional[RiskAssessment],
        kb_entries: List[KnowledgeEntry],
        extra_guidance: str = "",
        language: str = "en",
    ) -> str:
        """Generate a medically safe awareness response via Gemini Interactions API or Demo Mode."""
        lang_meta = get_language_meta(language)
        lang_rule = (
            f"IMPORTANT LANGUAGE REQUIREMENT: Write your entire response naturally, empathetically, "
            f"and clearly in {lang_meta['name']} ({lang_meta['native_name']}). "
            f"Keep all non-diagnostic medical safety guardrails strictly intact."
        )
        if self._client is not None:
            try:
                prompt = self._build_prompt(
                    user_message=user_message,
                    history=history,
                    profile=profile,
                    risk=risk,
                    kb_entries=kb_entries,
                    extra_guidance=f"{extra_guidance}\n{lang_rule}".strip(),
                )
                kwargs = {
                    "model": self.settings.gemini_model,
                    "input": prompt,
                    "system_instruction": f"{SYSTEM_INSTRUCTION}\n\n{lang_rule}",
                    "store": False,  # Privacy-first: do not retain health conversations server-side
                }
                if self.settings.enable_google_search:
                    kwargs["tools"] = [{"type": "google_search"}]

                interaction = self._client.interactions.create(**kwargs)
                raw_text = (interaction.output_text or "").strip()
                if raw_text:
                    safe_text, _ = enforce_non_diagnostic_guardrails(raw_text)
                    return safe_text
            except Exception as exc:
                logger.warning("Gemini API call failed; using structured fallback response: %s", exc)

        return self._generate_demo_reply(user_message, profile, risk, kb_entries, language=language)

    def _generate_demo_reply(
        self,
        user_message: str,
        profile: IntakeProfile,
        risk: Optional[RiskAssessment],
        kb_entries: List[KnowledgeEntry],
        language: str = "en",
    ) -> str:
        """Structured, empathetic response grounded in the curated KB when running without an API key."""
        t = get_translation(language)
        parts: List[str] = []

        if risk is not None and (risk.triggered_indicators or language != "en"):
            parts.append(f"**{risk.headline}**")
            parts.append(risk.summary)
            if risk.screening_recommendations and language == "en":
                recs = "\n".join(f"- {rec}" for rec in risk.screening_recommendations)
                parts.append(f"**Preventive & Screening Suggestions:**\n{recs}")
        elif kb_entries:
            primary = kb_entries[0]
            signs = "\n".join(f"- {s}" for s in primary.early_warning_signs[:4])
            parts.append(f"Here is helpful educational information about **{primary.title}**:\n\n{primary.summary}")
            parts.append(f"**Key early warning signs to know:**\n{signs}")
            parts.append(f"**Screening guidance:** {primary.screening_guidance}")
        else:
            parts.append(t["greeting_free"])

        parts.append(t["disclaimer"])
        safe_text, _ = enforce_non_diagnostic_guardrails("\n\n".join(parts))
        return safe_text
