"""Deterministic Symptom Awareness & Medical Rules Engine.

Evaluates structured user responses (age, family history, reproductive history,
lifestyle factors, and reported symptoms) and converts them into transparent,
non-diagnostic awareness guidance signals (Low / Moderate / High).
"""

import re
from typing import List, Set, Tuple

from app.i18n import get_translation
from app.models import CancerTopic, IntakeProfile, RiskAssessment, RiskTier


# High-priority symptoms (English + multilingual keywords) that warrant prompt clinical evaluation
HIGH_PRIORITY_SYMPTOMS: List[Tuple[str, str, CancerTopic]] = [
    (r"(breast\s+lump|lump\s+in\s+(my\s+)?breast|underarm\s+lump|armpit\s+lump|thickening|bulto\s+(nuevo\s+)?en\s+el\s+seno|boule\s+au\s+sein|n[oó]dulo\s+na\s+mama|nodulo\s+al\s+seno|knoten\s+in\s+der\s+brust|kvr[zž]ic[au]\s+u\s+dojci|كتلة\s+(جديدة\s+)?في\s+الثدي|乳房.*しこり|स्तन\s+में.*गांठ|ογκ[ιί]διο\s+στ[οο]ν\s+μαστ[οό]|mememde\s+(yeni\s+bir\s+)?kitle|چھاتی\s+میں.*گلٹی|benjolan\s+(baru\s+)?di\s+payudara|уплотнение\s+в\s+груди|uvimbe\s+(mpya\s+)?kwenye\s+titi)", "New breast or underarm lump/thickening", CancerTopic.BREAST),
    (r"(bloody\s+nipple|nipple\s+discharge|nipple\s+(retraction|inverted|turning\s+inward)|skin\s+dimpling|orange\s+peel)", "Nipple changes or breast skin dimpling", CancerTopic.BREAST),
    (r"(post[- ]?menopausal\s+bleeding|bleeding\s+after\s+menopause|spotting\s+after\s+menopause|sangrado\s+despu[eé]s\s+de\s+la\s+menopausia|saignements?\s+apr[eè]s\s+la\s+m[eé]nopause)", "Vaginal bleeding or spotting after menopause", CancerTopic.UTERINE),
    (r"(bleeding\s+after\s+(sex|intercourse)|post[- ]?coital\s+bleeding)", "Bleeding after intercourse", CancerTopic.CERVICAL),
    (r"(bleeding\s+between\s+periods|abnormal\s+(vaginal\s+)?bleeding|unusual\s+(vaginal\s+)?bleeding|very\s+heavy\s+bleeding|sangrado\s+vaginal|saignements?\s+vaginaux\s+inhabituels|sangramento\s+vaginal\s+incomum|sanguinamento\s+vaginale\s+anomalo|ungew[oö]hnliche\s+vaginale\s+blutung|neuobi[cč]ajeno\s+vaginalno\s+krvarenje|نزيف\s+مهبلي\s+غير\s+معتاد|不正出血|असामान्य\s+योनि\s+रक्तस्राव|ασυν[ηή]θιστη\s+κολπικ[ηή]\s+αιμορραγ[ιί]α|ola[gğ]and[ıi][sş][ıi]\s+vajinal\s+kanama|غیر\s+معمولی.*خون|perdarahan\s+vagina\s+tidak\s+biasa|необычное\s+вагинальное\s+кровотечение|damu\s+ukeni\s+isiyo\s+ya\s+kawaida)", "Abnormal or intermenstrual vaginal bleeding", CancerTopic.UTERINE),
    (r"(persistent\s+bloating|bloating\s+(for|over)\s+(weeks|months)|constant\s+bloating|hinchaz[oó]n\s+persistente|ballonnements?\s+persistants?|incha[cç]o\s+persistente|gonfiore\s+persistente|anhaltende\s+bl[aä]hungen|uporn[au]\s+nadutost|انتفاخ\s+مستمر|お腹の張り.*続|लगातार\s+पेट\s+फूलना|επ[ιί]μονο\s+φο[υύ]σκωμα|ge[cç]meyen\s+[sş]i[sş]kinlik|مسلسل\s+پیٹ\s+پھولنا|kembung\s+menetap|постоянное\s+вздутие|tumbo\s+linajaa\s+gesi\s+muda\s+mrefu)", "Persistent abdominal bloating", CancerTopic.OVARIAN),
    (r"(unexplained\s+weight\s+loss|losing\s+weight\s+without\s+trying)", "Unexplained weight loss", CancerTopic.GENERAL),
]

# Moderate-priority / persistent symptoms to monitor and discuss with a doctor
MODERATE_SYMPTOMS: List[Tuple[str, str, CancerTopic]] = [
    (r"\b(pelvic\s+pain|abdominal\s+pain|pelvic\s+pressure|lower\s+belly\s+pain)\b", "Pelvic or abdominal pain/pressure", CancerTopic.OVARIAN),
    (r"\b(full\s+quickly|early\s+satiety|trouble\s+eating|loss\s+of\s+appetite)\b", "Feeling full quickly or reduced appetite", CancerTopic.OVARIAN),
    (r"\b(urinary\s+urgency|peeing\s+(more\s+)?often|frequent\s+urination)\b", "New or persistent urinary urgency/frequency", CancerTopic.OVARIAN),
    (r"\b(unusual\s+discharge|watery\s+discharge|foul[- ]?smelling\s+discharge|blood[- ]?tinged\s+discharge)\b", "Unusual vaginal discharge", CancerTopic.CERVICAL),
    (r"\b(breast\s+pain|breast\s+swelling|breast\s+redness|skin\s+changes\s+on\s+breast)\b", "Persistent breast pain, redness, or skin changes", CancerTopic.BREAST),
    (r"\b(pain\s+during\s+(sex|intercourse))\b", "Pain during intercourse", CancerTopic.CERVICAL),
    (r"\b(bloating|bloated)\b", "Abdominal bloating", CancerTopic.OVARIAN),
    (r"\b(fatigue|extreme\s+tiredness)\b", "Persistent unexplained fatigue", CancerTopic.GENERAL),
]

FAMILY_HISTORY_PATTERNS: List[Tuple[str, str, CancerTopic, int]] = [
    (r"\b(brca|brca1|brca2)\b", "Known BRCA1/BRCA2 genetic history", CancerTopic.BREAST, 3),
    (r"\b(lynch\s+syndrome)\b", "Known Lynch syndrome family history", CancerTopic.UTERINE, 3),
    (r"\b(breast\s+cancer)\b", "Family history of breast cancer", CancerTopic.BREAST, 2),
    (r"\b(ovarian\s+cancer)\b", "Family history of ovarian cancer", CancerTopic.OVARIAN, 2),
    (r"\b(uterine\s+cancer|endometrial\s+cancer|womb\s+cancer)\b", "Family history of uterine/endometrial cancer", CancerTopic.UTERINE, 2),
    (r"\b(cervical\s+cancer)\b", "Family history of cervical cancer", CancerTopic.CERVICAL, 1),
    (r"\b(mother|sister|grandmother|aunt|daughter|family)\b.*\b(cancer)\b", "Family history of cancer", CancerTopic.GENERAL, 1),
]

LIFESTYLE_PATTERNS: List[Tuple[str, str]] = [
    (r"\b(smok(e|ing|er)|cigarettes|vaping|tobacco)\b", "Tobacco/smoking exposure"),
    (r"\b(heavy\s+alcohol|drink\s+daily|regular\s+alcohol|alcohol)\b", "Alcohol consumption"),
    (r"\b(sedentary|no\s+exercise|rarely\s+exercise|overweight|obesity|high\s+bmi)\b", "Modifiable weight/activity factors"),
]


def parse_age_from_text(text: str) -> int | None:
    """Extract a plausible age (12–120) from user text."""
    match = re.search(r"\b(\d{2,3})\b", text)
    if match:
        val = int(match.group(1))
        if 12 <= val <= 120:
            return val
    return None


def get_age_group(age: int | None) -> str | None:
    if age is None:
        return None
    if age < 25:
        return "Under 25"
    if age < 40:
        return "25–39"
    if age < 50:
        return "40–49"
    if age < 65:
        return "50–64"
    return "65+"


def extract_profile_signals(text: str, profile: IntakeProfile) -> IntakeProfile:
    """Parse free-text mentions of symptoms, family history, reproductive info, or lifestyle into the profile."""
    lower = text.lower()

    # Check menopause / postmenopausal mentions
    if re.search(r"\b(post[- ]?menopausal|after\s+menopause|past\s+menopause|in\s+menopause)\b", lower):
        profile.is_postmenopausal = True

    # Family history signals
    for pattern, label, _, _ in FAMILY_HISTORY_PATTERNS:
        if re.search(pattern, lower) and label not in profile.family_history:
            # Avoid matching "no family history of breast cancer"
            if not re.search(r"\b(no|none|don'?t\s+have|never)\b.{0,25}" + pattern, lower):
                profile.family_history.append(label)

    # Lifestyle signals
    for pattern, label in LIFESTYLE_PATTERNS:
        if re.search(pattern, lower) and label not in profile.lifestyle_factors:
            if not re.search(r"\b(no|never|don'?t|non[- ]?smoker|quit)\b.{0,20}" + pattern, lower):
                profile.lifestyle_factors.append(label)

    # Symptom signals (skip negated mentions)
    for pattern, label, _ in HIGH_PRIORITY_SYMPTOMS + MODERATE_SYMPTOMS:
        if re.search(pattern, lower) and label not in profile.symptoms:
            if not re.search(r"\b(no|none|without|never|don'?t\s+have|not\s+having)\b.{0,25}" + pattern, lower):
                profile.symptoms.append(label)

    return profile


def evaluate_risk(profile: IntakeProfile, latest_text: str = "", language: str = "en") -> RiskAssessment:
    """Evaluate awareness risk tier (Low / Moderate / High) from intake profile + latest message."""
    combined_symptoms_text = " ".join(
        filter(None, [profile.symptoms_raw, " ".join(profile.symptoms), latest_text])
    ).lower()
    combined_family_text = " ".join(
        filter(None, [profile.family_history_raw, " ".join(profile.family_history), latest_text])
    ).lower()

    indicators: List[str] = []
    topics: Set[CancerTopic] = set()
    score = 0
    high_flag = False

    # 1. Evaluate high-priority symptoms
    for pattern, label, topic in HIGH_PRIORITY_SYMPTOMS:
        if re.search(pattern, combined_symptoms_text):
            if not re.search(r"\b(no|none|without|never|don'?t\s+have|not\s+having)\b.{0,25}" + pattern, combined_symptoms_text):
                if label not in indicators:
                    indicators.append(label)
                topics.add(topic)
                score += 4
                high_flag = True

    # Special rule: postmenopausal + any vaginal bleeding/spotting
    if profile.is_postmenopausal and re.search(r"\b(bleeding|spotting)\b", combined_symptoms_text):
        if not re.search(r"\b(no|none|without)\b.{0,20}\b(bleeding|spotting)\b", combined_symptoms_text):
            label = "Vaginal bleeding or spotting after menopause"
            if label not in indicators:
                indicators.append(label)
            topics.add(CancerTopic.UTERINE)
            score += 5
            high_flag = True

    # 2. Evaluate moderate symptoms
    moderate_count = 0
    for pattern, label, topic in MODERATE_SYMPTOMS:
        if re.search(pattern, combined_symptoms_text):
            if not re.search(r"\b(no|none|without|never|don'?t\s+have|not\s+having)\b.{0,25}" + pattern, combined_symptoms_text):
                if label not in indicators:
                    indicators.append(label)
                    moderate_count += 1
                topics.add(topic)
                score += 2

    # Persistent ovarian cluster (2+ symptoms like bloating + pelvic pain + early fullness + urinary urgency)
    if moderate_count >= 2 and CancerTopic.OVARIAN in topics:
        score += 2

    # 3. Evaluate family history / hereditary factors
    for pattern, label, topic, weight in FAMILY_HISTORY_PATTERNS:
        if re.search(pattern, combined_family_text):
            if not re.search(r"\b(no|none|don'?t\s+have|never)\b.{0,25}" + pattern, combined_family_text):
                if label not in indicators:
                    indicators.append(label)
                topics.add(topic)
                score += weight

    # 4. Evaluate lifestyle factors
    for factor in profile.lifestyle_factors:
        if factor not in indicators:
            indicators.append(factor)
            score += 1

    # 5. Age-based screening recommendations
    screening_recs: List[str] = []
    age = profile.age
    if age is not None:
        if 21 <= age <= 65:
            screening_recs.append(
                "Routine cervical screening (Pap test every 3 years for ages 21–29; HPV test or co-testing every 5 years, or Pap every 3 years, for ages 30–65)."
            )
            topics.add(CancerTopic.CERVICAL)
        if age >= 40:
            screening_recs.append(
                "Regular screening mammograms (typically starting at age 40, every 1–2 years based on your clinician's guidance and personal risk)."
            )
            topics.add(CancerTopic.BREAST)
        if age < 27:
            screening_recs.append(
                "Ask a healthcare provider about HPV vaccination if you have not already completed the series."
            )
            topics.add(CancerTopic.CERVICAL)
    else:
        screening_recs.append(
            "Discuss age-appropriate breast (mammogram) and cervical (Pap/HPV) screening schedules with a primary care clinician or gynecologist."
        )

    if any("BRCA" in ind or "Lynch" in ind or "Family history" in ind for ind in indicators):
        screening_recs.append(
            "Because of your family history, consider asking a clinician whether genetic counseling or earlier/enhanced screening is right for you."
        )

    # 6. Determine Risk Awareness Tier (localized headline & summary)
    t_risk = get_translation(language)["risk"]
    if high_flag or score >= 6:
        tier = RiskTier.HIGH
        headline, summary = t_risk["high"]
        recommend_doctor = True
        urgent = True
    elif score >= 3 or moderate_count >= 1:
        tier = RiskTier.MODERATE
        headline, summary = t_risk["moderate"]
        recommend_doctor = True
        urgent = False
    else:
        tier = RiskTier.LOW
        headline, summary = t_risk["low"]
        recommend_doctor = False
        urgent = False

    if not topics:
        topics = {CancerTopic.GENERAL, CancerTopic.BREAST, CancerTopic.CERVICAL}

    return RiskAssessment(
        tier=tier,
        headline=headline,
        summary=summary,
        triggered_indicators=indicators,
        screening_recommendations=screening_recs,
        relevant_topics=sorted(topics, key=lambda t: t.value),
        recommend_doctor_visit=recommend_doctor,
        urgent_evaluation_advised=urgent,
    )
