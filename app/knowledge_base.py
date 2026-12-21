"""Curated public-health knowledge base & trusted awareness resource retriever.

Grounded in established public-health guidance (WHO, NHS, CDC, ACS, ACOG).
Educational awareness only — never diagnostic.
"""

from dataclasses import dataclass
from typing import List, Set

from app.models import AwarenessArticle, CancerTopic


@dataclass(frozen=True)
class KnowledgeEntry:
    id: str
    topic: CancerTopic
    title: str
    keywords: List[str]
    early_warning_signs: List[str]
    prevention_strategies: List[str]
    screening_guidance: str
    summary: str


KNOWLEDGE_BASE: List[KnowledgeEntry] = [
    KnowledgeEntry(
        id="kb-breast",
        topic=CancerTopic.BREAST,
        title="Breast Cancer Awareness, Early Signs & Screening",
        keywords=[
            "breast", "lump", "nipple", "dimpling", "mammogram", "brca",
            "armpit", "axilla", "discharge", "skin", "swelling", "dense",
        ],
        early_warning_signs=[
            "A new lump or thickening in the breast or underarm (armpit)",
            "Changes in breast size, shape, or contour",
            "Skin dimpling, puckering, redness, or flakiness (similar to an orange peel)",
            "Nipple changes such as inward turning (retraction) or unusual discharge (especially bloody)",
            "Persistent localized breast pain that does not resolve with menstrual cycles",
        ],
        prevention_strategies=[
            "Maintain a healthy weight and engage in regular physical activity",
            "Limit alcohol intake and avoid smoking",
            "Know your family history (including BRCA1/BRCA2 or Lynch syndrome) and discuss genetic counseling if relevant",
            "Stay familiar with how your breasts normally look and feel and report changes promptly",
        ],
        screening_guidance=(
            "Many major guidelines (such as USPSTF and ACS) recommend regular screening mammograms "
            "starting around age 40 (every 1–2 years depending on personal risk and local guidelines). "
            "Individuals with strong family history or genetic mutations may benefit from earlier or additional MRI screening."
        ),
        summary=(
            "Breast cancer is the most common cancer in women worldwide, and early detection through "
            "routine mammography and prompt evaluation of new breast changes significantly improves outcomes."
        ),
    ),
    KnowledgeEntry(
        id="kb-cervical",
        topic=CancerTopic.CERVICAL,
        title="Cervical Cancer Awareness, HPV Prevention & Screening",
        keywords=[
            "cervical", "cervix", "pap", "smear", "hpv", "bleeding", "intercourse",
            "discharge", "pelvic", "vaccine", "gardasil", "spotting",
        ],
        early_warning_signs=[
            "Vaginal bleeding between periods, after sexual intercourse, or after menopause",
            "Unusual watery, pink, or foul-smelling vaginal discharge",
            "Persistent pelvic pain or pain during intercourse",
        ],
        prevention_strategies=[
            "HPV vaccination (recommended routinely in adolescence and up to age 26, or through shared clinical decision-making up to age 45)",
            "Routine cervical screening (Pap test and/or primary HPV test) to detect precancerous changes early",
            "Avoid smoking, which increases the risk of persistent high-risk HPV infection",
        ],
        screening_guidance=(
            "Routine cervical screening typically begins at age 21–25 depending on national guidelines: "
            "Pap test every 3 years (ages 21–29), and primary HPV testing every 5 years, co-testing every 5 years, "
            "or Pap test every 3 years for ages 30–65."
        ),
        summary=(
            "Cervical cancer is one of the most preventable cancers thanks to HPV vaccination and regular "
            "cervical screening that catches precancerous cell changes before cancer develops."
        ),
    ),
    KnowledgeEntry(
        id="kb-ovarian",
        topic=CancerTopic.OVARIAN,
        title="Ovarian Cancer Awareness & Persistent Symptom Signals",
        keywords=[
            "ovarian", "ovary", "bloating", "pelvic", "abdominal", "full quickly",
            "appetite", "urinary", "urgency", "frequency", "brca", "lynch",
        ],
        early_warning_signs=[
            "Persistent abdominal bloating that does not come and go",
            "Pelvic or abdominal pain or pressure",
            "Difficulty eating or feeling full quickly (early satiety)",
            "New, persistent urinary urgency or frequency",
            "Unexplained fatigue, indigestion, or changes in bowel habits lasting more than 2–3 weeks",
        ],
        prevention_strategies=[
            "Know your family history of ovarian, breast, or colorectal cancers (BRCA1/2 and Lynch syndrome)",
            "Discuss genetic counseling with a clinician if multiple relatives had breast, ovarian, or uterine cancers",
            "Track persistent abdominal or pelvic symptoms lasting longer than 2 weeks and share a symptom diary with your doctor",
        ],
        screening_guidance=(
            "There is currently no routine population screening test proven effective for average-risk individuals. "
            "Symptom awareness and prompt medical evaluation of persistent (>2–3 weeks) bloating, pelvic pain, "
            "early fullness, or urinary changes are key. High-risk individuals should consult a gynecologic oncologist or genetic counselor."
        ),
        summary=(
            "Ovarian cancer symptoms can be subtle and overlap with common digestive or urinary issues, "
            "so paying attention to new symptoms that are persistent and frequent is especially important."
        ),
    ),
    KnowledgeEntry(
        id="kb-uterine",
        topic=CancerTopic.UTERINE,
        title="Uterine / Endometrial Cancer Awareness & Warning Signs",
        keywords=[
            "uterine", "endometrial", "uterus", "womb", "postmenopausal", "menopause",
            "bleeding", "heavy periods", "spotting", "lynch", "pcos", "estrogen",
        ],
        early_warning_signs=[
            "Any vaginal bleeding or spotting after menopause (even light or a single episode)",
            "Bleeding between periods or unusually heavy, prolonged menstrual bleeding before menopause",
            "Unusual watery or blood-tinged vaginal discharge after menopause",
            "Persistent pelvic pain, pressure, or pain during urination or intercourse",
        ],
        prevention_strategies=[
            "Maintain a healthy weight and regular physical activity",
            "Discuss hormone therapy options (balanced estrogen + progestin if you have a uterus) with your doctor",
            "Manage conditions such as diabetes, hypertension, or PCOS with regular medical follow-up",
            "Evaluate family history for Lynch syndrome (hereditary colorectal/endometrial cancer)",
        ],
        screening_guidance=(
            "No routine screening test is recommended for average-risk people without symptoms. "
            "However, ANY postmenopausal vaginal bleeding or persistent abnormal uterine bleeding should be "
            "evaluated promptly by a healthcare professional (often with a pelvic ultrasound or endometrial check)."
        ),
        summary=(
            "Uterine (endometrial) cancer is often caught early because abnormal vaginal bleeding — "
            "especially after menopause — prompts an early visit to a clinician."
        ),
    ),
]


TRUSTED_ARTICLES: List[AwarenessArticle] = [
    AwarenessArticle(
        id="art-who-breast",
        title="Breast Cancer Fact Sheet & Early Detection",
        source="World Health Organization (WHO)",
        url="https://www.who.int/news-room/fact-sheets/detail/breast-cancer",
        topics=[CancerTopic.BREAST],
        summary="Global overview of breast cancer warning signs, risk factors, and early detection strategies.",
    ),
    AwarenessArticle(
        id="art-cdc-breast",
        title="Breast Cancer Symptoms & Screening Guidelines",
        source="Centers for Disease Control and Prevention (CDC)",
        url="https://www.cdc.gov/breast-cancer/symptoms/index.html",
        topics=[CancerTopic.BREAST],
        summary="Clear guide to breast changes to watch for, mammogram timing, and questions to ask your doctor.",
    ),
    AwarenessArticle(
        id="art-who-cervical",
        title="Cervical Cancer Prevention, HPV & Screening",
        source="World Health Organization (WHO)",
        url="https://www.who.int/news-room/fact-sheets/detail/cervical-cancer",
        topics=[CancerTopic.CERVICAL],
        summary="Evidence-based guidance on HPV vaccination, routine cervical screening, and early signs.",
    ),
    AwarenessArticle(
        id="art-nhs-cervical",
        title="Cervical Screening & Symptoms Guide",
        source="NHS",
        url="https://www.nhs.uk/conditions/cervical-cancer/symptoms/",
        topics=[CancerTopic.CERVICAL],
        summary="Patient-friendly overview of cervical cancer symptoms and when to book a GP or gynecology visit.",
    ),
    AwarenessArticle(
        id="art-cdc-ovarian",
        title="Ovarian Cancer Symptoms & Risk Awareness",
        source="Centers for Disease Control and Prevention (CDC)",
        url="https://www.cdc.gov/ovarian-cancer/symptoms/index.html",
        topics=[CancerTopic.OVARIAN],
        summary="How to recognize persistent bloating, pelvic pain, early fullness, and urinary changes.",
    ),
    AwarenessArticle(
        id="art-nhs-ovarian",
        title="Ovarian Cancer — Symptoms & Seeing a Doctor",
        source="NHS",
        url="https://www.nhs.uk/conditions/ovarian-cancer/symptoms/",
        topics=[CancerTopic.OVARIAN],
        summary="Practical guidance on tracking symptom frequency and preparing for an appointment.",
    ),
    AwarenessArticle(
        id="art-acs-uterine",
        title="Endometrial (Uterine) Cancer Signs, Symptoms & Prevention",
        source="American Cancer Society (ACS)",
        url="https://www.cancer.org/cancer/types/endometrial-cancer/detection-diagnosis-staging/signs-and-symptoms.html",
        topics=[CancerTopic.UTERINE],
        summary="Why postmenopausal and abnormal bleeding should be checked early, plus risk-reduction tips.",
    ),
    AwarenessArticle(
        id="art-cdc-gynecologic",
        title="Inside Knowledge: Gynecologic Cancers Overview",
        source="Centers for Disease Control and Prevention (CDC)",
        url="https://www.cdc.gov/gynecologic-cancer/index.html",
        topics=[CancerTopic.GENERAL, CancerTopic.CERVICAL, CancerTopic.OVARIAN, CancerTopic.UTERINE],
        summary="Comprehensive public-health awareness hub covering cervical, ovarian, and uterine cancers.",
    ),
    AwarenessArticle(
        id="art-acs-screening",
        title="Cancer Screening Guidelines by Age",
        source="American Cancer Society (ACS)",
        url="https://www.cancer.org/cancer/screening/american-cancer-society-guidelines-for-the-early-detection-of-cancer.html",
        topics=[CancerTopic.GENERAL, CancerTopic.BREAST, CancerTopic.CERVICAL],
        summary="Age-based preventive screening recommendations and how to personalize them with your doctor.",
    ),
]


def retrieve_knowledge(query: str, topics: List[CancerTopic] | None = None, limit: int = 2) -> List[KnowledgeEntry]:
    """Retrieve the most relevant curated knowledge base entries for a query and/or topic list."""
    q_lower = query.lower()
    topic_set: Set[CancerTopic] = set(topics or [])

    scored = []
    for entry in KNOWLEDGE_BASE:
        score = 0
        if entry.topic in topic_set:
            score += 4
        for kw in entry.keywords:
            if kw in q_lower:
                score += 2
        if score > 0:
            scored.append((score, entry))

    if not scored:
        # Return general overview across breast & cervical if nothing matched specifically
        return KNOWLEDGE_BASE[:limit]

    scored.sort(key=lambda item: item[0], reverse=True)
    return [entry for _, entry in scored[:limit]]


def recommend_articles(
    query: str = "",
    topics: List[CancerTopic] | None = None,
    limit: int = 3,
) -> List[AwarenessArticle]:
    """Recommend trusted public-health awareness articles based on active topics and user message."""
    inferred_topics: Set[CancerTopic] = set(topics or [])
    q_lower = query.lower()

    for entry in KNOWLEDGE_BASE:
        if any(kw in q_lower for kw in entry.keywords):
            inferred_topics.add(entry.topic)

    if not inferred_topics:
        inferred_topics = {CancerTopic.GENERAL, CancerTopic.BREAST, CancerTopic.CERVICAL}

    scored = []
    for article in TRUSTED_ARTICLES:
        overlap = len(inferred_topics.intersection(article.topics))
        if overlap > 0:
            scored.append((overlap, article))

    scored.sort(key=lambda item: item[0], reverse=True)
    selected = [article for _, article in scored[:limit]]

    # Ensure at least 2 helpful general resources if few matched
    if len(selected) < 2:
        for article in TRUSTED_ARTICLES:
            if article not in selected:
                selected.append(article)
            if len(selected) >= limit:
                break

    return selected


def format_knowledge_for_prompt(entries: List[KnowledgeEntry]) -> str:
    """Render retrieved knowledge entries as concise context for the LLM system/user prompt."""
    if not entries:
        return ""
    blocks = []
    for entry in entries:
        signs = "; ".join(entry.early_warning_signs)
        prevention = "; ".join(entry.prevention_strategies)
        blocks.append(
            f"### {entry.title}\n"
            f"- Overview: {entry.summary}\n"
            f"- Early warning signs: {signs}\n"
            f"- Prevention: {prevention}\n"
            f"- Screening: {entry.screening_guidance}"
        )
    return "\n\n".join(blocks)
