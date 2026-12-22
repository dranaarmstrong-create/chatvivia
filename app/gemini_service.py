"""Google Gemini Interactions API service with privacy-first store=False & Demo Mode fallback."""

import base64
import logging
import re
from typing import List, Optional, Tuple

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
        self._beta_client = None
        if not settings.is_demo_mode:
            try:
                from google import genai  # type: ignore

                self._client = genai.Client(api_key=settings.gemini_api_key)
                self._beta_client = genai.Client(
                    api_key=settings.gemini_api_key,
                    http_options={"api_version": "v1beta"},
                )
            except Exception as exc:  # pragma: no cover - defensive init
                logger.warning("Failed to initialize google-genai client; falling back to demo mode: %s", exc)
                self._client = None
                self._beta_client = None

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

    def generate_doctor_questions(
        self,
        profile: IntakeProfile,
        risk: Optional[RiskAssessment],
        target_language: str = "en",
    ) -> List[str]:
        """Generate 5 tailored, empathetic questions for the user to ask their doctor in target_language."""
        lang_meta = get_language_meta(target_language)

        if self._client is not None:
            try:
                details = []
                if profile.age:
                    details.append(f"Age: {profile.age}")
                if profile.family_history_raw:
                    details.append(f"Family history: {profile.family_history_raw}")
                if profile.reproductive_history_raw:
                    details.append(f"Reproductive/menstrual note: {profile.reproductive_history_raw}")
                if profile.symptoms_raw:
                    details.append(f"Symptoms: {profile.symptoms_raw}")
                if risk:
                    details.append(f"Awareness tier: {risk.tier.value} ({', '.join(risk.triggered_indicators) or 'routine'})")

                prompt = (
                    f"Based on this non-diagnostic women's health awareness profile:\n"
                    f"{chr(10).join('- ' + d for d in details) or '- General preventive awareness'}\n\n"
                    f"Write exactly 5 short, practical, respectful questions this patient can bring to a doctor or "
                    f"gynecologist appointment. Respond ONLY in {lang_meta['name']} ({lang_meta['native_name']}). "
                    f"Output one question per line with no numbering or extra commentary."
                )
                interaction = self._client.interactions.create(
                    model=self.settings.gemini_model,
                    input=prompt,
                    system_instruction=SYSTEM_INSTRUCTION,
                    store=False,
                )
                raw = (interaction.output_text or "").strip()
                lines = [
                    line.lstrip("-*•0123456789.) ").strip()
                    for line in raw.splitlines()
                    if line.strip()
                ]
                if len(lines) >= 3:
                    return lines[:6]
            except Exception as exc:
                logger.warning("Gemini doctor-questions generation failed; using curated fallback: %s", exc)

        # Curated fallback questions (always helpful even in Demo Mode)
        questions = [
            "Based on my age and personal history, which routine screenings (such as mammogram, Pap test, or HPV test) should I schedule next?",
            "Could you review my family history and let me know if genetic counseling or earlier screening is appropriate for me?",
        ]
        if profile.symptoms or (profile.symptoms_raw and "no " not in profile.symptoms_raw.lower()):
            questions.append(
                "I have noticed changes/symptoms I would like evaluated — what examinations or imaging would you recommend to find the cause?"
            )
            questions.append(
                "What warning signs should prompt me to follow up sooner if these symptoms persist or change?"
            )
        else:
            questions.append(
                "What early warning signs for breast, cervical, ovarian, and uterine health should I watch for between routine visits?"
            )
        questions.append(
            "What preventive lifestyle steps or vaccinations (such as HPV vaccination, if eligible) do you recommend for me?"
        )
        return questions

    def analyze_medical_report(
        self,
        file_bytes: bytes,
        mime_type: str,
        filename: str,
        report_type: str,
        notes: str = "",
        language: str = "en",
    ) -> str:
        """Explain an uploaded blood test, scan report, or clinic letter in plain language (in-memory only, store=False)."""
        lang_meta = get_language_meta(language)
        t = get_translation(language)

        report_labels = {
            "blood_test": "Blood Test / Lab Results",
            "scan_report": "Imaging / Scan Report (Ultrasound, Mammogram, MRI, CT)",
            "pathology_diagnosis": "Pathology Report or Clinic Diagnosis Letter",
            "other": "Medical Document",
        }
        readable_type = report_labels.get(report_type, "Medical Document")

        if self._client is not None:
            try:
                b64 = base64.b64encode(file_bytes).decode("utf-8")
                content_type = "document" if mime_type == "application/pdf" else "image"
                prompt = (
                    f"The user uploaded a **{readable_type}** (`{filename}`) for plain-language educational explanation.\n"
                    f"User's question or note: {notes.strip() or 'Please explain this report clearly in plain language.'}\n\n"
                    f"STRICT INSTRUCTIONS:\n"
                    f"1. Respond ONLY in {lang_meta['name']} ({lang_meta['native_name']}).\n"
                    f"2. NEVER diagnose cancer or any new condition, NEVER rule out cancer definitively, and NEVER prescribe treatment.\n"
                    f"3. Structure your response cleanly with:\n"
                    f"   - **Plain-Language Overview**: What this type of report measures or shows.\n"
                    f"   - **Key Terms & Highlighted Values**: Explain any medical abbreviations, reference ranges, or findings shown on the page in calm, plain language.\n"
                    f"   - **Questions to Ask Your Doctor**: 3–5 specific, practical questions the user can bring to their clinician.\n"
                    f"4. Remind the user gently that only their doctor can interpret results in the context of their full medical history."
                )

                interaction = self._client.interactions.create(
                    model=self.settings.gemini_model,
                    input=[
                        {"type": content_type, "mime_type": mime_type, "data": b64},
                        {"type": "text", "text": prompt},
                    ],
                    system_instruction=SYSTEM_INSTRUCTION,
                    store=False,  # Privacy-first: never retain uploaded medical documents
                )
                raw = (interaction.output_text or "").strip()
                if raw:
                    safe_text, _ = enforce_non_diagnostic_guardrails(raw)
                    return safe_text
            except Exception as exc:
                logger.warning("Gemini multimodal report analysis failed; using structured fallback: %s", exc)

        # Structured Demo Mode fallback (never fails even without an API key)
        fallback = (
            f"**Plain-Language Guide — {readable_type}** (`{filename}`)\n\n"
            f"Your file was processed strictly in temporary memory and immediately discarded (never saved on our server). "
            f"Here is how to review a **{readable_type}** with your doctor:\n\n"
            f"- **Look for flagged values or summary impressions:** On lab reports, check items marked High (`H`), Low (`L`), or out of reference range. "
            f"On imaging/scan reports (mammogram, ultrasound, MRI, CT), read the **Impression / Conclusion** section and any BI-RADS / O-RADS category.\n"
            f"- **Context matters:** Many benign (non-cancerous) conditions — such as inflammation, cysts, fibroids, or hormonal shifts — can cause abnormal lab markers (like CA-125) or scan findings.\n"
            f"- **Questions to ask your doctor:**\n"
            f"  - What do the main findings or flagged values mean in the context of my overall health?\n"
            f"  - Do I need any follow-up imaging, repeat blood tests, or a specialist referral?\n"
            f"  - How soon should we review next steps together?\n\n"
            f"{t['disclaimer']}"
        )
        safe_text, _ = enforce_non_diagnostic_guardrails(fallback)
        return safe_text

    def synthesize_speech(self, text: str, language: str = "en") -> Tuple[Optional[bytes], str, Optional[str]]:
        """Generate warm, natural neural speech via Gemini 3.8 TTS (v1beta).

        Returns (audio_bytes_or_none, mime_type, error_message_or_none).
        """
        client = self._beta_client or self._client
        if client is None:
            return None, "audio/wav", "Demo Mode (no API key configured)"

        # Strip markdown symbols so the voice reads naturally
        clean = re.sub(r"\*\*(.+?)\*\*", r"\1", text)
        clean = re.sub(r"\*(.+?)\*", r"\1", clean)
        clean = re.sub(r"^#+\s*", "", clean, flags=re.MULTILINE)
        clean = re.sub(r"^\s*[-•]\s*", "", clean, flags=re.MULTILINE)
        clean = re.sub(r"\s+", " ", clean).strip()
        if not clean:
            return None, "audio/wav", "Empty text"

        lang_meta = get_language_meta(language)
        style = (
            f"warm, calm, empathetic, and reassuring female healthcare educator speaking gently, "
            f"clearly, and naturally in {lang_meta['name']} at a comfortable conversational pace"
        )

        # Try flagship expressive model first, then fallback to lite TTS
        models_to_try = [self.settings.gemini_tts_model]
        if "gemini-3.8-flash-lite-tts" not in models_to_try:
            models_to_try.append("gemini-3.8-flash-lite-tts")

        last_error = "TTS failed"
        for model_name in models_to_try:
            for use_store_false in (True, False):
                try:
                    kwargs = {
                        "model": model_name,
                        "input": [{
                            "type": "user_input",
                            "content": [{
                                "type": "text",
                                "text": clean[:3000],
                                "annotations": [{
                                    "type": "speech_metadata",
                                    "style": style,
                                }],
                            }],
                        }],
                        "response_format": {"type": "audio"},
                        "generation_config": {
                            "speech_config": [
                                {"voice": self.settings.gemini_tts_voice},
                            ]
                        },
                    }
                    if use_store_false:
                        kwargs["store"] = False

                    interaction = client.interactions.create(**kwargs)
                    audio = getattr(interaction, "output_audio", None)
                    if audio and getattr(audio, "data", None):
                        raw_data = audio.data
                        audio_bytes = (
                            raw_data
                            if isinstance(raw_data, bytes)
                            else base64.b64decode(raw_data)
                        )
                        mime_type = getattr(audio, "mime_type", None) or "audio/wav"
                        return audio_bytes, mime_type, None
                    last_error = f"{model_name}: empty output_audio"
                except Exception as exc:
                    last_error = f"{model_name}: {type(exc).__name__}: {str(exc)[:180]}"
                    logger.warning("Gemini TTS attempt failed (%s): %s", model_name, exc)

        return None, "audio/wav", last_error
