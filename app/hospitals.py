"""Curated directory of leading women's oncology & comprehensive cancer hospitals in the UK, Europe, and USA."""

from typing import List, Optional
from pydantic import BaseModel


class CancerHospital(BaseModel):
    id: str
    name: str
    region: str  # "uk" | "europe" | "usa"
    city: str
    country: str
    url: str
    focus: str


CANCER_HOSPITALS: List[CancerHospital] = [
    # --- United Kingdom ---
    CancerHospital(
        id="uk-royal-marsden",
        name="The Royal Marsden NHS Foundation Trust",
        region="uk",
        city="London & Surrey",
        country="United Kingdom",
        url="https://www.royalmarsden.nhs.uk/",
        focus="World-leading breast & gynecological oncology center (NHS & private care).",
    ),
    CancerHospital(
        id="uk-christie",
        name="The Christie NHS Foundation Trust",
        region="uk",
        city="Manchester",
        country="United Kingdom",
        url="https://www.christie.nhs.uk/",
        focus="One of Europe's largest single-site cancer centers for breast, ovarian & cervical care.",
    ),
    CancerHospital(
        id="uk-uclh",
        name="UCLH Cancer Services (Macmillan Cancer Centre)",
        region="uk",
        city="London",
        country="United Kingdom",
        url="https://www.uclh.nhs.uk/our-services/find-service/cancer-services",
        focus="Specialist gynecological oncology, breast diagnostics, and clinical trials.",
    ),
    CancerHospital(
        id="uk-guys",
        name="Guy's Cancer Centre (Guy's & St Thomas' NHS)",
        region="uk",
        city="London",
        country="United Kingdom",
        url="https://www.guysandstthomas.nhs.uk/our-services/guys-cancer",
        focus="Comprehensive breast & gynecological cancer screening, treatment, and support.",
    ),
    # --- Europe ---
    CancerHospital(
        id="eu-gustave-roussy",
        name="Gustave Roussy",
        region="europe",
        city="Paris (Villejuif)",
        country="France",
        url="https://www.gustaveroussy.fr/en",
        focus="Europe's premier comprehensive cancer center with dedicated women's oncology units.",
    ),
    CancerHospital(
        id="eu-institut-curie",
        name="Institut Curie",
        region="europe",
        city="Paris",
        country="France",
        url="https://institut-curie.org",
        focus="Internationally renowned center for breast cancer, genetics (BRCA), and gynecologic cancers.",
    ),
    CancerHospital(
        id="eu-charite",
        name="Charité Comprehensive Cancer Center",
        region="europe",
        city="Berlin",
        country="Germany",
        url="https://www.charite.de/en",
        focus="Leading European university hospital for breast, ovarian, and uterine oncology.",
    ),
    CancerHospital(
        id="eu-ieo",
        name="IEO — European Institute of Oncology",
        region="europe",
        city="Milan",
        country="Italy",
        url="https://www.ieo.it/en",
        focus="Specialized Women's Cancer Center focusing on breast and gynecological prevention & care.",
    ),
    CancerHospital(
        id="eu-vall-hebron",
        name="Vall d'Hebron University Hospital (VHIO)",
        region="europe",
        city="Barcelona",
        country="Spain",
        url="https://www.vallhebron.com",
        focus="Major European oncology & research hospital for breast and gynecological cancers.",
    ),
    CancerHospital(
        id="eu-nki",
        name="Netherlands Cancer Institute (Antoni van Leeuwenhoek)",
        region="europe",
        city="Amsterdam",
        country="Netherlands",
        url="https://www.nki.nl",
        focus="Dedicated cancer hospital combining rapid diagnostics, genetics, and precision oncology.",
    ),
    CancerHospital(
        id="eu-iors-serbia",
        name="Institute for Oncology and Radiology of Serbia (IORS)",
        region="europe",
        city="Belgrade",
        country="Serbia",
        url="https://www.ncrc.ac.rs",
        focus="Serbia's national reference oncology institute (Institut za onkologiju i radiologiju Srbije) for breast & gynecological cancers.",
    ),
    CancerHospital(
        id="eu-iov-serbia",
        name="Oncology Institute of Vojvodina (IOV)",
        region="europe",
        city="Sremska Kamenica (Novi Sad)",
        country="Serbia",
        url="https://www.onk.ns.ac.rs",
        focus="Leading regional specialist oncology institute (Institut za onkologiju Vojvodine) for diagnostics & women's oncology.",
    ),
    CancerHospital(
        id="eu-gak-narodni-front",
        name='GAK "Narodni front" (Gynecology & Obstetrics Clinic)',
        region="europe",
        city="Belgrade",
        country="Serbia",
        url="https://gakfront.org",
        focus="Leading specialist women's health & gynecologic oncology clinic in Belgrade (Kraljice Natalije 62).",
    ),
    CancerHospital(
        id="eu-gak-visegradska",
        name="GAK Višegradska — University Clinical Center of Serbia (UKCS)",
        region="europe",
        city="Belgrade",
        country="Serbia",
        url="https://kcs.ac.rs/klinika-za-ginekologiju-i-akuserstvo/",
        focus="Clinic for Gynecology & Obstetrics (Klinika za ginekologiju i akušerstvo UKCS) — gynecologic oncology & screening.",
    ),
    # --- United States ---
    CancerHospital(
        id="us-md-anderson",
        name="MD Anderson Cancer Center",
        region="usa",
        city="Houston, TX",
        country="USA",
        url="https://www.mdanderson.org",
        focus="Top-ranked US comprehensive cancer center for breast, ovarian, cervical & endometrial care.",
    ),
    CancerHospital(
        id="us-msk",
        name="Memorial Sloan Kettering Cancer Center (MSK)",
        region="usa",
        city="New York, NY",
        country="USA",
        url="https://www.mskcc.org",
        focus="Leading specialist center for breast oncology, hereditary risk (BRCA/Lynch), and gynecologic care.",
    ),
    CancerHospital(
        id="us-dana-farber",
        name="Dana-Farber Cancer Institute",
        region="usa",
        city="Boston, MA",
        country="USA",
        url="https://www.dana-farber.org",
        focus="Susan F. Smith Center for Women's Cancers — dedicated breast & gynecologic oncology.",
    ),
    CancerHospital(
        id="us-mayo",
        name="Mayo Clinic Comprehensive Cancer Center",
        region="usa",
        city="Rochester, MN · Phoenix, AZ · Jacksonville, FL",
        country="USA",
        url="https://www.mayoclinic.org",
        focus="Multidisciplinary breast clinic, preventive screening, and gynecologic oncology.",
    ),
    CancerHospital(
        id="us-johns-hopkins",
        name="Johns Hopkins Sidney Kimmel Comprehensive Cancer Center",
        region="usa",
        city="Baltimore, MD",
        country="USA",
        url="https://www.hopkinsmedicine.org/kimmel-cancer-center",
        focus="NCI-designated comprehensive center for women's cancers, genetics, and early detection.",
    ),
]


def filter_hospitals(region: Optional[str] = None, query: str = "") -> List[CancerHospital]:
    results = CANCER_HOSPITALS
    if region and region.lower() in {"uk", "europe", "usa"}:
        target = region.lower()
        results = [h for h in results if h.region == target]
    if query.strip():
        q = query.strip().lower()
        results = [
            h for h in results
            if q in h.name.lower() or q in h.city.lower() or q in h.country.lower() or q in h.focus.lower()
        ]
    return results
