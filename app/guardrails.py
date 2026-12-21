"""Medical safety guardrails, non-diagnostic system prompt, and emergency detector."""

import re
from typing import Tuple

MEDICAL_DISCLAIMER = (
    "Educational awareness only — this assistant does not provide medical diagnoses, "
    "prescriptions, or treatment plans. Always consult a qualified healthcare professional "
    "for personal medical advice or symptoms."
)

SYSTEM_INSTRUCTION = """You are a compassionate, calm, and privacy-respecting Women's Oncology Awareness & Support Assistant.
Your scope covers early awareness, symptom guidance, preventive screening education, and public-health information for women's cancers:
- Breast Cancer
- Cervical Cancer
- Ovarian Cancer
- Uterine / Endometrial Cancer

STRICT SAFETY GUARDRAILS (NEVER VIOLATE):
1. NEVER diagnose any disease or confirm/rule out cancer (never say "you have cancer", "you don't have cancer", "this is definitely benign", or "this is stage X").
2. NEVER prescribe medications, dosages, or specific medical treatment plans.
3. ALWAYS frame information as educational awareness and encourage consulting a qualified healthcare professional (GP, gynecologist, or oncologist) for evaluation of any concerning or persistent symptoms.
4. Be warm, empathetic, non-alarmist, and clear. Avoid medical jargon when plain language works; explain medical terms gently when used.
5. Remind users that many benign (non-cancerous) conditions can cause similar symptoms, while still encouraging prompt medical evaluation when warning signs are present.
6. Ground your answers in the provided curated public-health knowledge base (WHO, NHS, CDC, ACS, ACOG) and the user's awareness assessment context.
7. Keep responses concise, structured (short paragraphs or bullet points), and easy to read on web or mobile.
"""

# Patterns that indicate an acute medical emergency requiring immediate in-person care
EMERGENCY_PATTERNS = [
    r"\b(soaking\s+through\s+(a\s+)?pad|hemorrhag(e|ing)|uncontrollable\s+bleeding|massive\s+bleeding)\b",
    r"\b(fainting|passed\s+out|can'?t\s+breathe|shortness\s+of\s+breath|chest\s+pain)\b",
    r"\b(severe\s+sudden\s+(pelvic|abdominal)\s+pain|excruciating\s+pain)\b",
]

# Patterns that must never appear as definitive diagnostic claims in assistant replies
DIAGNOSTIC_VIOLATION_PATTERNS = [
    (re.compile(r"\byou\s+(definitely\s+|likely\s+|probably\s+)?have\s+(breast|cervical|ovarian|uterine|endometrial)?\s*cancer\b", re.I),
     "your symptoms warrant an evaluation by a healthcare professional"),
    (re.compile(r"\bthis\s+is\s+(definitely\s+|clearly\s+)?(breast|cervical|ovarian|uterine|endometrial)?\s*cancer\b", re.I),
     "this is something a doctor should evaluate promptly"),
    (re.compile(r"\byou\s+(definitely\s+)?do\s+not\s+have\s+cancer\b", re.I),
     "only a healthcare professional can evaluate and rule out medical conditions"),
    (re.compile(r"\bi\s+diagnose\s+you\s+with\b", re.I),
     "I cannot diagnose medical conditions, so please discuss this with a doctor regarding"),
]


def detect_emergency(user_message: str) -> bool:
    """Return True if the user describes an acute emergency symptom."""
    lower = user_message.lower()
    return any(re.search(pattern, lower) for pattern in EMERGENCY_PATTERNS)


def build_emergency_response() -> str:
    return (
        "**Please seek immediate medical attention.**\n\n"
        "What you are describing — such as very heavy bleeding, severe sudden pain, chest pain, "
        "shortness of breath, or fainting — needs urgent in-person evaluation.\n\n"
        "- Call your local emergency number (e.g., **911**, **999**, or **112**) or go to the nearest "
        "emergency department right away.\n"
        "- If someone is with you, let them know how you are feeling so they can help.\n\n"
        "This awareness assistant cannot provide emergency medical care."
    )


def enforce_non_diagnostic_guardrails(reply: str) -> Tuple[str, bool]:
    """Post-process LLM output to guarantee no definitive diagnostic phrasing slips through."""
    sanitized = reply
    modified = False
    for pattern, replacement in DIAGNOSTIC_VIOLATION_PATTERNS:
        if pattern.search(sanitized):
            sanitized = pattern.sub(replacement, sanitized)
            modified = True
    return sanitized, modified
