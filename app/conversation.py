"""Privacy-first in-memory session manager & structured oncology awareness workflow.

Follows the proposal workflow:
Greeting -> Basic Info (Age, Family History, Menstrual/Reproductive History, Lifestyle)
-> Symptom Questions -> Symptom Analysis Engine -> Low/Moderate/High Risk Response
-> Recommend Awareness Articles -> Ongoing Educational Q&A.
"""

from datetime import datetime, timedelta, timezone
from typing import Dict, List, Optional, Tuple
import uuid

from app.gemini_service import GeminiService
from app.guardrails import (
    MEDICAL_DISCLAIMER,
    build_emergency_response,
    detect_emergency,
)
from app.knowledge_base import recommend_articles, retrieve_knowledge
from app.models import (
    ChatMessage,
    ChatResponse,
    IntakeStep,
    QuickReply,
    SessionState,
)
from app.risk_engine import (
    evaluate_risk,
    extract_profile_signals,
    get_age_group,
    parse_age_from_text,
)


STEP_PROMPTS: Dict[IntakeStep, Tuple[str, List[QuickReply]]] = {
    IntakeStep.AGE: (
        "First, what is your **age** (or age range)? This helps tailor routine screening awareness.",
        [
            QuickReply(label="Under 25", value="I am 22"),
            QuickReply(label="25–39", value="I am 32"),
            QuickReply(label="40–49", value="I am 44"),
            QuickReply(label="50–64", value="I am 56"),
            QuickReply(label="65+", value="I am 68"),
        ],
    ),
    IntakeStep.FAMILY_HISTORY: (
        "Thank you. Do you have any **family history** of breast, ovarian, uterine/endometrial, or cervical cancer "
        "(or known genetic markers like BRCA1/BRCA2 or Lynch syndrome)?",
        [
            QuickReply(label="No known family history", value="No known family history of cancer"),
            QuickReply(label="Breast cancer in family", value="My mother or sister had breast cancer"),
            QuickReply(label="Ovarian / Uterine cancer", value="Family history of ovarian or uterine cancer"),
            QuickReply(label="BRCA / Lynch syndrome", value="Known BRCA or Lynch syndrome in family"),
            QuickReply(label="Unsure", value="I am not sure about my family history"),
        ],
    ),
    IntakeStep.REPRODUCTIVE_HISTORY: (
        "Next, could you share a brief note on your **menstrual and reproductive history** — for example, "
        "whether you are pre-menopausal or post-menopausal, and whether you are up to date with Pap/HPV screenings?",
        [
            QuickReply(label="Pre-menopausal, up-to-date screening", value="Pre-menopausal and up to date with cervical screening"),
            QuickReply(label="Pre-menopausal, overdue screening", value="Pre-menopausal and overdue for cervical screening"),
            QuickReply(label="Post-menopausal", value="I am post-menopausal"),
            QuickReply(label="Prefer to skip", value="Prefer to skip this question"),
        ],
    ),
    IntakeStep.LIFESTYLE: (
        "Thank you for sharing. Are there any **lifestyle factors** you'd like us to keep in mind "
        "(such as smoking, alcohol intake, or physical activity)?",
        [
            QuickReply(label="Non-smoker, active", value="Non-smoker, regular exercise, minimal alcohol"),
            QuickReply(label="Current/recent smoker", value="I currently smoke"),
            QuickReply(label="Regular alcohol use", value="I drink alcohol regularly"),
            QuickReply(label="Low physical activity", value="Mostly sedentary lifestyle"),
            QuickReply(label="Prefer to skip", value="No specific lifestyle factors to note"),
        ],
    ),
    IntakeStep.SYMPTOMS: (
        "Finally, are you currently experiencing any **new or persistent symptoms** you'd like awareness guidance on? "
        "(For example: a breast lump or skin change, unusual vaginal bleeding/spotting, persistent bloating, pelvic pain, or none.)",
        [
            QuickReply(label="No current symptoms", value="No current symptoms, just learning about prevention"),
            QuickReply(label="Breast lump or nipple change", value="I noticed a new breast lump"),
            QuickReply(label="Unusual vaginal bleeding", value="I have unusual vaginal bleeding or spotting"),
            QuickReply(label="Persistent bloating / pelvic pain", value="I have persistent bloating and pelvic pain"),
            QuickReply(label="Unusual vaginal discharge", value="I have unusual vaginal discharge"),
        ],
    ),
}

POST_ASSESSMENT_QUICK_REPLIES: List[QuickReply] = [
    QuickReply(label="Questions to ask my doctor", value="What questions should I ask my doctor at an appointment?"),
    QuickReply(label="Breast cancer early signs", value="Tell me about breast cancer early warning signs and screening"),
    QuickReply(label="Cervical screening & HPV", value="Explain cervical cancer screening and HPV prevention"),
    QuickReply(label="Ovarian & uterine signs", value="What are the warning signs of ovarian and uterine cancer?"),
]


class ConversationManager:
    """In-memory, zero-disk-persistence session manager."""

    def __init__(self, gemini_service: GeminiService, ttl_minutes: int = 45) -> None:
        self.gemini = gemini_service
        self.ttl = timedelta(minutes=ttl_minutes)
        self._sessions: Dict[str, SessionState] = {}

    def _cleanup_expired(self) -> None:
        now = datetime.now(timezone.utc)
        expired_ids = [
            sid for sid, sess in self._sessions.items()
            if now - sess.updated_at > self.ttl
        ]
        for sid in expired_ids:
            self._sessions.pop(sid, None)

    def create_session(self, guided_mode: bool = True) -> ChatResponse:
        self._cleanup_expired()
        session_id = uuid.uuid4().hex
        now = datetime.now(timezone.utc)

        if guided_mode:
            greeting = (
                "Hello and welcome to **ChatVivia**, your Women's Oncology Awareness & Support Assistant.\n\n"
                "I can walk you through a short, private **5-question awareness check** covering age, family history, "
                "reproductive history, lifestyle, and any symptoms — and then share personalized preventive screening "
                "guidance and trusted educational resources.\n\n"
                "*Your session stays strictly in temporary memory and is never saved to disk. I provide health education "
                "and awareness only, not medical diagnoses.*\n\n"
                f"{STEP_PROMPTS[IntakeStep.AGE][0]}"
            )
            step = IntakeStep.AGE
            quick_replies = STEP_PROMPTS[IntakeStep.AGE][1]
        else:
            greeting = (
                "Hello and welcome to **ChatVivia**, your Women's Oncology Awareness & Support Assistant.\n\n"
                "Ask me anything about **breast, cervical, ovarian, or uterine/endometrial cancer** — "
                "including early warning signs, preventive screening guidelines, or how to prepare for a doctor's visit. "
                "Your chat is kept only in temporary memory and never stored on disk."
            )
            step = IntakeStep.COMPLETED
            quick_replies = POST_ASSESSMENT_QUICK_REPLIES

        state = SessionState(
            session_id=session_id,
            created_at=now,
            updated_at=now,
            intake_step=step,
            guided_mode=guided_mode,
            messages=[ChatMessage(role="assistant", content=greeting)],
        )
        self._sessions[session_id] = state

        return ChatResponse(
            session_id=session_id,
            reply=greeting,
            intake_step=step,
            guided_mode=guided_mode,
            profile=state.profile,
            risk_assessment=None,
            recommended_articles=recommend_articles(limit=2),
            quick_replies=quick_replies,
            mode=self.gemini.active_mode,
            disclaimer=MEDICAL_DISCLAIMER,
        )

    def get_session(self, session_id: str) -> Optional[SessionState]:
        self._cleanup_expired()
        return self._sessions.get(session_id)

    def delete_session(self, session_id: str) -> bool:
        """Immediately erase all session data from memory."""
        return self._sessions.pop(session_id, None) is not None

    def handle_message(self, session_id: str, user_message: str) -> ChatResponse:
        self._cleanup_expired()
        state = self._sessions.get(session_id)
        if state is None:
            raise KeyError(f"Session '{session_id}' not found or expired.")

        clean_msg = user_message.strip()
        state.messages.append(ChatMessage(role="user", content=clean_msg))
        state.updated_at = datetime.now(timezone.utc)

        # 1. Always check for acute emergency symptoms first
        if detect_emergency(clean_msg):
            emergency_reply = build_emergency_response()
            state.messages.append(ChatMessage(role="assistant", content=emergency_reply))
            risk = evaluate_risk(state.profile, latest_text=clean_msg)
            state.risk_assessment = risk
            return ChatResponse(
                session_id=state.session_id,
                reply=emergency_reply,
                intake_step=state.intake_step,
                guided_mode=state.guided_mode,
                profile=state.profile,
                risk_assessment=risk,
                recommended_articles=recommend_articles(clean_msg, risk.relevant_topics, limit=3),
                quick_replies=[],
                mode=self.gemini.active_mode,
                disclaimer=MEDICAL_DISCLAIMER,
            )

        # Extract any incidental health signals from free text
        extract_profile_signals(clean_msg, state.profile)

        # 2. If in guided questionnaire flow, advance step-by-step
        if state.guided_mode and state.intake_step != IntakeStep.COMPLETED:
            return self._advance_guided_intake(state, clean_msg)

        # 3. Free conversational Q&A (post-intake or direct Q&A mode)
        risk = evaluate_risk(state.profile, latest_text=clean_msg)
        state.risk_assessment = risk
        kb_entries = retrieve_knowledge(clean_msg, topics=risk.relevant_topics, limit=2)
        articles = recommend_articles(clean_msg, topics=risk.relevant_topics, limit=3)

        reply = self.gemini.generate_reply(
            user_message=clean_msg,
            history=state.messages[:-1],
            profile=state.profile,
            risk=risk,
            kb_entries=kb_entries,
            extra_guidance="Answer the user's question empathetically using the curated knowledge base and awareness profile. Do not diagnose.",
        )

        state.messages.append(ChatMessage(role="assistant", content=reply))
        state.updated_at = datetime.now(timezone.utc)

        return ChatResponse(
            session_id=state.session_id,
            reply=reply,
            intake_step=state.intake_step,
            guided_mode=state.guided_mode,
            profile=state.profile,
            risk_assessment=risk,
            recommended_articles=articles,
            quick_replies=POST_ASSESSMENT_QUICK_REPLIES,
            mode=self.gemini.active_mode,
            disclaimer=MEDICAL_DISCLAIMER,
        )

    def _advance_guided_intake(self, state: SessionState, user_message: str) -> ChatResponse:
        current = state.intake_step

        if current == IntakeStep.AGE:
            parsed_age = parse_age_from_text(user_message)
            if parsed_age is not None:
                state.profile.age = parsed_age
                state.profile.age_group = get_age_group(parsed_age)
            else:
                state.profile.age_group = user_message[:40]
            next_step = IntakeStep.FAMILY_HISTORY

        elif current == IntakeStep.FAMILY_HISTORY:
            state.profile.family_history_raw = user_message
            next_step = IntakeStep.REPRODUCTIVE_HISTORY

        elif current == IntakeStep.REPRODUCTIVE_HISTORY:
            state.profile.reproductive_history_raw = user_message
            lower = user_message.lower()
            if "post-menopausal" in lower or "postmenopausal" in lower or "after menopause" in lower:
                state.profile.is_postmenopausal = True
            elif "pre-menopausal" in lower or "premenopausal" in lower:
                state.profile.is_postmenopausal = False
            if "up to date" in lower or "up-to-date" in lower:
                state.profile.up_to_date_screening = True
            elif "overdue" in lower:
                state.profile.up_to_date_screening = False
            next_step = IntakeStep.LIFESTYLE

        elif current == IntakeStep.LIFESTYLE:
            state.profile.lifestyle_raw = user_message
            next_step = IntakeStep.SYMPTOMS

        elif current == IntakeStep.SYMPTOMS:
            state.profile.symptoms_raw = user_message
            next_step = IntakeStep.COMPLETED

        else:
            next_step = IntakeStep.COMPLETED

        state.intake_step = next_step

        # If more intake steps remain, ask the next structured question
        if next_step != IntakeStep.COMPLETED:
            next_prompt, quick_replies = STEP_PROMPTS[next_step]
            state.messages.append(ChatMessage(role="assistant", content=next_prompt))
            return ChatResponse(
                session_id=state.session_id,
                reply=next_prompt,
                intake_step=next_step,
                guided_mode=state.guided_mode,
                profile=state.profile,
                risk_assessment=None,
                recommended_articles=recommend_articles(limit=2),
                quick_replies=quick_replies,
                mode=self.gemini.active_mode,
                disclaimer=MEDICAL_DISCLAIMER,
            )

        # Final intake step completed -> run Symptom Analysis & Risk Awareness Engine
        risk = evaluate_risk(state.profile, latest_text=user_message)
        state.risk_assessment = risk
        kb_entries = retrieve_knowledge(user_message, topics=risk.relevant_topics, limit=2)
        articles = recommend_articles(user_message, topics=risk.relevant_topics, limit=3)

        extra_guidance = (
            "The user has just completed the 5-step awareness check. "
            "Warmly summarize their personalized awareness guidance based on the Deterministic Risk Awareness Signal "
            "(Low / Moderate / High), highlight preventive screening steps, encourage seeing a doctor if appropriate, "
            "remind them this is educational awareness rather than a diagnosis, and invite any follow-up questions."
        )
        reply = self.gemini.generate_reply(
            user_message=user_message,
            history=state.messages[:-1],
            profile=state.profile,
            risk=risk,
            kb_entries=kb_entries,
            extra_guidance=extra_guidance,
        )

        state.messages.append(ChatMessage(role="assistant", content=reply))
        state.updated_at = datetime.now(timezone.utc)

        return ChatResponse(
            session_id=state.session_id,
            reply=reply,
            intake_step=IntakeStep.COMPLETED,
            guided_mode=state.guided_mode,
            profile=state.profile,
            risk_assessment=risk,
            recommended_articles=articles,
            quick_replies=POST_ASSESSMENT_QUICK_REPLIES,
            mode=self.gemini.active_mode,
            disclaimer=MEDICAL_DISCLAIMER,
        )
