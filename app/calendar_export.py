"""RFC 5545 (.ics) preventive screening reminder generator (zero-storage, privacy-first)."""

from datetime import datetime, timedelta, timezone
from typing import List, Tuple
import uuid

from app.models import IntakeProfile, RiskAssessment


def _ics_escape(text: str) -> str:
    return (
        text.replace("\\", "\\\\")
        .replace(";", "\\;")
        .replace(",", "\\,")
        .replace("\n", "\\n")
    )


def _format_ics_date(dt: datetime) -> str:
    return dt.strftime("%Y%m%d")


def _format_ics_timestamp(dt: datetime) -> str:
    return dt.strftime("%Y%m%dT%H%M%SZ")


def build_screening_ics(profile: IntakeProfile, risk: RiskAssessment | None = None) -> str:
    """Generate a personalized RFC 5545 .ics calendar file for preventive screening reminders."""
    now = datetime.now(timezone.utc)
    dtstamp = _format_ics_timestamp(now)
    age = profile.age

    # Build tailored screening reminder events (Title, Days from now, Description)
    events: List[Tuple[str, int, str]] = []

    if risk and risk.recommend_doctor_visit:
        days = 7 if risk.urgent_evaluation_advised else 14
        events.append((
            "ChatVivia Reminder: Schedule Doctor / Gynecology Check-In",
            days,
            "Follow up with a healthcare professional to discuss the symptoms or risk factors noted in your ChatVivia awareness check. Remember: ChatVivia provides awareness only, not a diagnosis.",
        ))

    if age is None or age >= 40:
        events.append((
            "ChatVivia Reminder: Preventive Mammogram / Breast Screening Check",
            30,
            "Review your breast screening schedule (mammogram every 1–2 years starting around age 40, or earlier if you have family history) with your clinician.",
        ))

    if age is None or (21 <= age <= 65):
        events.append((
            "ChatVivia Reminder: Cervical Screening (Pap / HPV) Check",
            45,
            "Check that your routine cervical screening (Pap test every 3 years for ages 21–29; HPV test or co-testing every 5 years for ages 30–65) is up to date.",
        ))

    if age is not None and age < 27:
        events.append((
            "ChatVivia Reminder: Ask Clinician About HPV Vaccination",
            30,
            "If you have not completed the HPV vaccination series, ask your healthcare provider about eligibility and protection against cervical cancer.",
        ))

    # Always include a gentle annual preventive wellness check reminder
    events.append((
        "ChatVivia Annual Women's Preventive Health Check-In",
        365,
        "Annual reminder to review breast, cervical, ovarian, and uterine preventive health awareness and routine screenings with your doctor. Visit https://chatvivia.com anytime.",
    ))

    lines: List[str] = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//ChatVivia//Women Oncology Awareness//EN",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        "X-WR-CALNAME:ChatVivia Preventive Screening Reminders",
    ]

    for title, offset_days, description in events:
        start_dt = now + timedelta(days=offset_days)
        end_dt = start_dt + timedelta(days=1)
        uid = f"{uuid.uuid4().hex}@chatvivia.com"
        lines.extend([
            "BEGIN:VEVENT",
            f"UID:{uid}",
            f"DTSTAMP:{dtstamp}",
            f"DTSTART;VALUE=DATE:{_format_ics_date(start_dt)}",
            f"DTEND;VALUE=DATE:{_format_ics_date(end_dt)}",
            f"SUMMARY:{_ics_escape(title)}",
            f"DESCRIPTION:{_ics_escape(description)}",
            "URL:https://chatvivia.com",
            "END:VEVENT",
        ])

    lines.append("END:VCALENDAR")
    return "\r\n".join(lines) + "\r\n"
