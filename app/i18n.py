"""Internationalization (i18n) catalog for ChatVivia.

Supports 10 languages with native UI strings, 5-step guided awareness prompts,
quick replies, risk tier headlines, disclaimers, and RTL direction metadata.
"""

from typing import Dict, List, TypedDict


class LanguageMeta(TypedDict):
    code: str
    name: str
    native_name: str
    rtl: bool


SUPPORTED_LANGUAGES: List[LanguageMeta] = [
    {"code": "en", "name": "English", "native_name": "English", "rtl": False},
    {"code": "es", "name": "Spanish", "native_name": "Español", "rtl": False},
    {"code": "fr", "name": "French", "native_name": "Français", "rtl": False},
    {"code": "pt", "name": "Portuguese", "native_name": "Português", "rtl": False},
    {"code": "it", "name": "Italian", "native_name": "Italiano", "rtl": False},
    {"code": "de", "name": "German", "native_name": "Deutsch", "rtl": False},
    {"code": "sr", "name": "Serbian", "native_name": "Srpski", "rtl": False},
    {"code": "ar", "name": "Arabic", "native_name": "العربية", "rtl": True},
    {"code": "ja", "name": "Japanese", "native_name": "日本語", "rtl": False},
    {"code": "hi", "name": "Hindi", "native_name": "हिन्दी", "rtl": False},
    {"code": "el", "name": "Greek", "native_name": "Ελληνικά", "rtl": False},
    {"code": "tr", "name": "Turkish", "native_name": "Türkçe", "rtl": False},
    {"code": "ur", "name": "Urdu", "native_name": "اردو", "rtl": True},
    {"code": "id", "name": "Indonesian", "native_name": "Bahasa Indonesia", "rtl": False},
    {"code": "ru", "name": "Russian", "native_name": "Русский", "rtl": False},
    {"code": "sw", "name": "Swahili", "native_name": "Kiswahili", "rtl": False},
]

SUPPORTED_CODES = {lang["code"] for lang in SUPPORTED_LANGUAGES}


def normalize_language(code: str | None) -> str:
    if not code:
        return "en"
    clean = code.strip().lower().split("-")[0]
    return clean if clean in SUPPORTED_CODES else "en"


def get_language_meta(code: str) -> LanguageMeta:
    norm = normalize_language(code)
    for lang in SUPPORTED_LANGUAGES:
        if lang["code"] == norm:
            return lang
    return SUPPORTED_LANGUAGES[0]


TRANSLATIONS: Dict[str, Dict] = {
    "en": {
        "disclaimer": (
            "Educational awareness only — ChatVivia does not provide medical diagnoses, "
            "prescriptions, or treatment plans. Always consult a qualified healthcare professional "
            "for personal medical advice or symptoms."
        ),
        "emergency": (
            "**Please seek immediate medical attention.**\n\n"
            "What you are describing — such as very heavy bleeding, severe sudden pain, chest pain, "
            "shortness of breath, or fainting — needs urgent in-person evaluation.\n\n"
            "- Call your local emergency number (e.g., **911**, **999**, or **112**) or go to the nearest "
            "emergency department right away.\n"
            "- If someone is with you, let them know how you are feeling so they can help.\n\n"
            "ChatVivia cannot provide emergency medical care."
        ),
        "greeting_guided": (
            "Hello and welcome to **ChatVivia**, your Women's Oncology Awareness & Support Assistant.\n\n"
            "I can walk you through a short, private **5-question awareness check** covering age, family history, "
            "reproductive history, lifestyle, and any symptoms — and then share personalized preventive screening "
            "guidance and trusted educational resources.\n\n"
            "*Your session stays strictly in temporary memory and is never saved to disk. I provide health education "
            "and awareness only, not medical diagnoses.*"
        ),
        "greeting_free": (
            "Hello and welcome to **ChatVivia**, your Women's Oncology Awareness & Support Assistant.\n\n"
            "Ask me anything about **breast, cervical, ovarian, or uterine/endometrial cancer** — "
            "including early warning signs, preventive screening guidelines, or how to prepare for a doctor's visit. "
            "Your chat is kept only in temporary memory and never stored on disk."
        ),
        "steps": {
            "age": (
                "First, what is your **age** (or age range)? This helps tailor routine screening awareness.",
                [("Under 25", "I am 22"), ("25–39", "I am 32"), ("40–49", "I am 44"), ("50–64", "I am 56"), ("65+", "I am 68")],
            ),
            "family_history": (
                "Thank you. Do you have any **family history** of breast, ovarian, uterine/endometrial, or cervical cancer "
                "(or known genetic markers like BRCA1/BRCA2 or Lynch syndrome)?",
                [
                    ("No known family history", "No known family history of cancer"),
                    ("Breast cancer in family", "My mother or sister had breast cancer"),
                    ("Ovarian / Uterine cancer", "Family history of ovarian or uterine cancer"),
                    ("BRCA / Lynch syndrome", "Known BRCA or Lynch syndrome in family"),
                    ("Unsure", "I am not sure about my family history"),
                ],
            ),
            "reproductive_history": (
                "Next, could you share a brief note on your **menstrual and reproductive history** — for example, "
                "whether you are pre-menopausal or post-menopausal, and whether you are up to date with Pap/HPV screenings?",
                [
                    ("Pre-menopausal, up-to-date screening", "Pre-menopausal and up to date with cervical screening"),
                    ("Pre-menopausal, overdue screening", "Pre-menopausal and overdue for cervical screening"),
                    ("Post-menopausal", "I am post-menopausal"),
                    ("Prefer to skip", "Prefer to skip this question"),
                ],
            ),
            "lifestyle": (
                "Thank you for sharing. Are there any **lifestyle factors** you'd like us to keep in mind "
                "(such as smoking, alcohol intake, or physical activity)?",
                [
                    ("Non-smoker, active", "Non-smoker, regular exercise, minimal alcohol"),
                    ("Current/recent smoker", "I currently smoke"),
                    ("Regular alcohol use", "I drink alcohol regularly"),
                    ("Low physical activity", "Mostly sedentary lifestyle"),
                    ("Prefer to skip", "No specific lifestyle factors to note"),
                ],
            ),
            "symptoms": (
                "Finally, are you currently experiencing any **new or persistent symptoms** you'd like awareness guidance on? "
                "(For example: a breast lump or skin change, unusual vaginal bleeding/spotting, persistent bloating, pelvic pain, or none.)",
                [
                    ("No current symptoms", "No current symptoms, just learning about prevention"),
                    ("Breast lump or nipple change", "I noticed a new breast lump"),
                    ("Unusual vaginal bleeding", "I have unusual vaginal bleeding or spotting"),
                    ("Persistent bloating / pelvic pain", "I have persistent bloating and pelvic pain"),
                    ("Unusual vaginal discharge", "I have unusual vaginal discharge"),
                ],
            ),
        },
        "post_replies": [
            ("Questions to ask my doctor", "What questions should I ask my doctor at an appointment?"),
            ("Breast cancer early signs", "Tell me about breast cancer early warning signs and screening"),
            ("Cervical screening & HPV", "Explain cervical cancer screening and HPV prevention"),
            ("Ovarian & uterine signs", "What are the warning signs of ovarian and uterine cancer?"),
        ],
        "risk": {
            "low": (
                "Routine Preventive Awareness",
                "Based on what you shared, no high-priority warning signs were identified. Staying up to date "
                "with routine screenings and knowing early warning signs are great proactive steps.",
            ),
            "moderate": (
                "Follow-Up & Preventive Discussion Advised",
                "You shared a few symptoms or background risk factors worth discussing with a doctor or "
                "gynecologist — especially if any symptoms are new or last longer than 2 weeks.",
            ),
            "high": (
                "Prompt Medical Check Recommended",
                "Some of the symptoms or risk factors you shared deserve a prompt evaluation by a healthcare "
                "professional. Many non-cancerous conditions can cause similar symptoms, so getting checked "
                "early is the best way to get clarity and peace of mind.",
            ),
        },
        "ui": {
            "subtitle": "Women's Oncology Early Awareness, Symptom Guidance & Preventive Education",
            "privacy_pill": "🔒 Private · Not Saved",
            "erase_btn": "Erase & Restart",
            "disclaimer_prefix": "Educational awareness only:",
            "disclaimer_body": "ChatVivia does not diagnose diseases or replace a doctor. If you have urgent or severe symptoms, please seek immediate medical care.",
            "step_prefix": "Awareness Check · Step",
            "of": "of",
            "skip_free": "Skip to free Q&A",
            "placeholder": "Share an answer or ask a question about breast, cervical, ovarian, or uterine health…",
            "send": "Send",
            "start_session": "Start a Session",
            "guided_btn": "5-Step Awareness Check",
            "free_btn": "Ask Freely",
            "signal_title": "Awareness Signal",
            "signal_pending": "Pending",
            "signal_headline_default": "Complete the check or share symptoms",
            "signal_summary_default": "As you share age, history, or symptoms, personalized non-diagnostic awareness signals and screening reminders will appear here.",
            "noted_factors": "Noted Factors",
            "screening_notes": "Preventive Screening Notes",
            "guides_title": "Trusted Public-Health Guides",
            "guides_caption": "Curated from WHO, NHS, CDC, and American Cancer Society",
            "thinking": "Thinking…",
        },
    },
    "es": {
        "disclaimer": (
            "Solo información educativa y de concientización — ChatVivia no ofrece diagnósticos médicos, "
            "recetas ni planes de tratamiento. Consulta siempre a un profesional de la salud."
        ),
        "emergency": (
            "**Por favor busca atención médica inmediata.**\n\n"
            "Los síntomas que describes — como sangrado muy abundante, dolor repentino intenso, dolor en el pecho, "
            "falta de aire o desmayos — requieren evaluación médica urgente.\n\n"
            "- Llama a tu número local de emergencias (p. ej., **911** o **112**) o acude a urgencias de inmediato.\n"
            "- Avisa a alguien cercano para que pueda ayudarte.\n\n"
            "ChatVivia no puede brindar atención médica de emergencia."
        ),
        "greeting_guided": (
            "Hola y bienvenida a **ChatVivia**, tu asistente de concientización y apoyo en oncología femenina.\n\n"
            "Puedo guiarte en un breve **chequeo privado de 5 preguntas** sobre edad, antecedentes familiares, "
            "historia reproductiva, estilo de vida y síntomas, para ofrecerte orientación preventiva y recursos confiables.\n\n"
            "*Tu sesión permanece solo en memoria temporal y nunca se guarda en disco. Solo brindo educación en salud, no diagnósticos médicos.*"
        ),
        "greeting_free": (
            "Hola y bienvenida a **ChatVivia**, tu asistente de concientización y apoyo en oncología femenina.\n\n"
            "Pregúntame lo que necesites sobre **cáncer de mama, cuello uterino, ovario o útero/endometrio**, "
            "incluyendo señales de alerta, exámenes preventivos o cómo prepararte para una consulta médica."
        ),
        "steps": {
            "age": (
                "Primero, ¿cuál es tu **edad** (o rango de edad)? Esto ayuda a adaptar la orientación sobre controles preventivos.",
                [("Menor de 25", "Tengo 22 años"), ("25–39", "Tengo 32 años"), ("40–49", "Tengo 44 años"), ("50–64", "Tengo 56 años"), ("65+", "Tengo 68 años")],
            ),
            "family_history": (
                "Gracias. ¿Tienes **antecedentes familiares** de cáncer de mama, ovario, útero o cuello uterino "
                "(o variantes genéticas como BRCA1/BRCA2 o síndrome de Lynch)?",
                [
                    ("Sin antecedentes familiares", "No tengo antecedentes familiares de cáncer"),
                    ("Cáncer de mama en la familia", "Mi madre o hermana tuvo cáncer de mama"),
                    ("Cáncer de ovario / útero", "Antecedentes familiares de cáncer de ovario o útero"),
                    ("BRCA / síndrome de Lynch", "BRCA o síndrome de Lynch en la familia"),
                    ("No estoy segura", "No estoy segura de mis antecedentes familiares"),
                ],
            ),
            "reproductive_history": (
                "A continuación, ¿podrías compartir un breve dato sobre tu **historia menstrual y reproductiva** — por ejemplo, "
                "si estás antes o después de la menopausia y si tus pruebas de Papanicolaou/VPH están al día?",
                [
                    ("Pre-menopausia, controles al día", "Pre-menopausia y con Papanicolaou al día"),
                    ("Pre-menopausia, controles pendientes", "Pre-menopausia y con controles atrasados"),
                    ("Post-menopausia", "Estoy en post-menopausia"),
                    ("Prefiero omitir", "Prefiero omitir esta pregunta"),
                ],
            ),
            "lifestyle": (
                "Gracias por compartirlo. ¿Hay algún factor de **estilo de vida** que debamos considerar "
                "(como tabaquismo, consumo de alcohol o actividad física)?",
                [
                    ("No fumo, activa", "No fumo, hago ejercicio regularmente"),
                    ("Fumo actualmente", "Fumo actualmente"),
                    ("Consumo regular de alcohol", "Consumo alcohol regularmente"),
                    ("Poca actividad física", "Estilo de vida mayormente sedentario"),
                    ("Prefiero omitir", "Sin factores específicos que señalar"),
                ],
            ),
            "symptoms": (
                "Por último, ¿presentas algún **síntoma nuevo o persistente** sobre el que quieras orientación? "
                "(Por ejemplo: un bulto en el seno, sangrado vaginal inusual, hinchazón abdominal persistente, dolor pélvico o ninguno.)",
                [
                    ("Sin síntomas actuales", "Sin síntomas actuales, solo quiero informarme"),
                    ("Bulto en el seno o cambio en el pezón", "Noté un bulto nuevo en el seno"),
                    ("Sangrado vaginal inusual", "Tengo sangrado vaginal o manchado inusual"),
                    ("Hinchazón persistente / dolor pélvico", "Tengo hinchazón persistente y dolor pélvico"),
                    ("Flujo vaginal inusual", "Tengo flujo vaginal inusual"),
                ],
            ),
        },
        "post_replies": [
            ("Preguntas para mi médico", "¿Qué preguntas debo hacerle a mi médico en la consulta?"),
            ("Señales de cáncer de mama", "Cuéntame sobre las señales tempranas y mamografías para el cáncer de mama"),
            ("Cribado cervical y VPH", "Explica el Papanicolaou, prueba de VPH y prevención cervical"),
            ("Señales de ovario y útero", "¿Cuáles son las señales de alerta del cáncer de ovario y útero?"),
        ],
        "risk": {
            "low": (
                "Concientización Preventiva de Rutina",
                "Según lo que compartiste, no se identificaron señales de alerta prioritarias. Mantener tus controles preventivos al día es un excelente paso.",
            ),
            "moderate": (
                "Se Aconseja Seguimiento Médico",
                "Compartiste algunos síntomas o factores de riesgo que vale la pena conversar con tu médica o ginecóloga, especialmente si persisten más de 2 semanas.",
            ),
            "high": (
                "Se Recomienda Consulta Médica Pronta",
                "Algunos de los síntomas o factores que mencionaste merecen una evaluación pronta por un profesional de salud. Muchas causas son benignas, pero revisarlo temprano da tranquilidad.",
            ),
        },
        "ui": {
            "subtitle": "Concientización Temprana, Orientación de Síntomas y Educación Preventiva",
            "privacy_pill": "🔒 Privado · No se guarda",
            "erase_btn": "Borrar y Reiniciar",
            "disclaimer_prefix": "Solo fines educativos:",
            "disclaimer_body": "ChatVivia no diagnostica enfermedades ni reemplaza a un médico. Ante síntomas urgentes, busca atención médica inmediata.",
            "step_prefix": "Chequeo de Concientización · Paso",
            "of": "de",
            "skip_free": "Ir a preguntas libres",
            "placeholder": "Escribe tu respuesta o pregunta sobre salud mamaria, cervical, ovárica o uterina…",
            "send": "Enviar",
            "start_session": "Iniciar Sesión",
            "guided_btn": "Chequeo de 5 Pasos",
            "free_btn": "Preguntar Libremente",
            "signal_title": "Señal de Concientización",
            "signal_pending": "Pendiente",
            "signal_headline_default": "Completa el chequeo o comparte síntomas",
            "signal_summary_default": "Al compartir tu edad, antecedentes o síntomas, aquí verás orientación preventiva no diagnóstica.",
            "noted_factors": "Factores Registrados",
            "screening_notes": "Notas de Detección Preventiva",
            "guides_title": "Guías Confiables de Salud Pública",
            "guides_caption": "Fuentes verificadas de OMS, NHS, CDC y ACS",
            "thinking": "Pensando…",
        },
    },
    "fr": {
        "disclaimer": (
            "Information éducative uniquement — ChatVivia ne pose pas de diagnostic médical et ne remplace pas "
            "une consultation. Consultez toujours un professionnel de santé."
        ),
        "emergency": (
            "**Veuillez consulter un service d'urgence immédiatement.**\n\n"
            "Les symptômes décrits (saignements très abondants, douleur soudaine intense, douleur thoracique, "
            "essoufflement ou malaise) nécessitent une prise en charge urgente.\n\n"
            "- Appelez le **15**, le **112** ou votre numéro d'urgence local.\n\n"
            "ChatVivia ne peut pas fournir de soins d'urgence."
        ),
        "greeting_guided": (
            "Bonjour et bienvenue sur **ChatVivia**, votre assistant de sensibilisation et de soutien en oncologie féminine.\n\n"
            "Je peux vous guider à travers un **bilan privé en 5 questions** (âge, antécédents familiaux, histoire reproductive, "
            "mode de vie et symptômes) puis partager des repères de dépistage et des ressources fiables.\n\n"
            "*Votre session reste uniquement en mémoire temporaire et n'est jamais enregistrée. Information éducative uniquement, jamais de diagnostic.*"
        ),
        "greeting_free": (
            "Bonjour et bienvenue sur **ChatVivia**, votre assistant de sensibilisation en oncologie féminine.\n\n"
            "Posez vos questions sur les **cancers du sein, du col de l'utérus, de l'ovaire ou de l'endomètre** : "
            "signes d'alerte, dépistages préventifs ou préparation d'une consultation médicale."
        ),
        "steps": {
            "age": (
                "Tout d'abord, quel est votre **âge** (ou tranche d'âge) ? Cela aide à adapter les repères de dépistage.",
                [("Moins de 25 ans", "J'ai 22 ans"), ("25–39 ans", "J'ai 32 ans"), ("40–49 ans", "J'ai 44 ans"), ("50–64 ans", "J'ai 56 ans"), ("65+ ans", "J'ai 68 ans")],
            ),
            "family_history": (
                "Merci. Avez-vous des **antécédents familiaux** de cancer du sein, de l'ovaire, de l'utérus ou du col "
                "(ou une prédisposition génétique BRCA1/2 ou syndrome de Lynch) ?",
                [
                    ("Aucun antécédent connu", "Aucun antécédent familial de cancer"),
                    ("Cancer du sein dans la famille", "Ma mère ou ma sœur a eu un cancer du sein"),
                    ("Cancer de l'ovaire / utérus", "Antécédents familiaux de cancer de l'ovaire ou de l'utérus"),
                    ("BRCA / syndrome de Lynch", "BRCA ou syndrome de Lynch connu dans la famille"),
                    ("Incertaine", "Je ne suis pas sûre de mes antécédents familiaux"),
                ],
            ),
            "reproductive_history": (
                "Ensuite, pouvez-vous préciser votre **situation menstruelle / reproductive** (pré- ou post-ménopause, "
                "et si vos dépistages frottis/HPV sont à jour) ?",
                [
                    ("Pré-ménopause, dépistage à jour", "Pré-ménopause et dépistage cervical à jour"),
                    ("Pré-ménopause, dépistage en retard", "Pré-ménopause et dépistage en retard"),
                    ("Post-ménopause", "Je suis ménopausée (post-ménopause)"),
                    ("Passer", "Je préfère passer cette question"),
                ],
            ),
            "lifestyle": (
                "Y a-t-il des **facteurs de mode de vie** à prendre en compte (tabac, alcool, activité physique) ?",
                [
                    ("Non-fumeuse, active", "Non-fumeuse, activité physique régulière"),
                    ("Fumeuse actuelle", "Je fume actuellement"),
                    ("Consommation régulière d'alcool", "Je consomme de l'alcool régulièrement"),
                    ("Activité physique faible", "Mode de vie plutôt sédentaire"),
                    ("Passer", "Aucun facteur particulier"),
                ],
            ),
            "symptoms": (
                "Enfin, ressentez-vous actuellement des **symptômes nouveaux ou persistants** ? "
                "(Ex. : boule au sein, saignements vaginaux inhabituels, ballonnements persistants, douleurs pelviennes, ou aucun.)",
                [
                    ("Aucun symptôme actuel", "Aucun symptôme actuel, je m'informe"),
                    ("Boule au sein / changement du mamelon", "J'ai remarqué une nouvelle boule au sein"),
                    ("Saignements vaginaux inhabituels", "J'ai des saignements vaginaux inhabituels"),
                    ("Ballonnements persistants / douleur pelvienne", "J'ai des ballonnements persistants et douleurs pelviennes"),
                    ("Pertes vaginales inhabituelles", "J'ai des pertes vaginales inhabituelles"),
                ],
            ),
        },
        "post_replies": [
            ("Questions pour mon médecin", "Quelles questions poser à mon médecin lors d'un rendez-vous ?"),
            ("Signes du cancer du sein", "Parlez-moi des signes précoces et du dépistage du cancer du sein"),
            ("Dépistage cervical & HPV", "Expliquez le dépistage du col de l'utérus et le vaccin HPV"),
            ("Signes ovaire & utérus", "Quels sont les signes d'alerte des cancers de l'ovaire et de l'utérus ?"),
        ],
        "risk": {
            "low": (
                "Sensibilisation Préventive de Routine",
                "Aucun signal d'alerte prioritaire n'a été relevé. Maintenir des dépistages réguliers est une excellente démarche.",
            ),
            "moderate": (
                "Discussion Médicale Conseillée",
                "Certains symptômes ou antécédents méritent d'être abordés avec un médecin ou gynécologue, surtout s'ils durent plus de 2 semaines.",
            ),
            "high": (
                "Avis Médical Rapide Recommandé",
                "Certains éléments partagés méritent une évaluation rapide par un professionnel de santé. De nombreuses causes sont bénignes, mais vérifier tôt est essentiel.",
            ),
        },
        "ui": {
            "subtitle": "Sensibilisation Précoce, Orientation des Symptômes & Éducation Préventive",
            "privacy_pill": "🔒 Privé · Non enregistré",
            "erase_btn": "Effacer et recommencer",
            "disclaimer_prefix": "Information éducative uniquement :",
            "disclaimer_body": "ChatVivia ne pose pas de diagnostic et ne remplace pas un médecin. En cas d'urgence, contactez immédiatement les secours.",
            "step_prefix": "Bilan de sensibilisation · Étape",
            "of": "sur",
            "skip_free": "Passer aux questions libres",
            "placeholder": "Écrivez votre réponse ou posez une question…",
            "send": "Envoyer",
            "start_session": "Démarrer une session",
            "guided_btn": "Bilan en 5 étapes",
            "free_btn": "Questions libres",
            "signal_title": "Signal de sensibilisation",
            "signal_pending": "En attente",
            "signal_headline_default": "Complétez le bilan ou décrivez vos symptômes",
            "signal_summary_default": "Vos repères préventifs non diagnostiques s'afficheront ici.",
            "noted_factors": "Éléments notés",
            "screening_notes": "Repères de dépistage",
            "guides_title": "Guides de santé publique fiables",
            "guides_caption": "Sélectionnés auprès de l'OMS, NHS, CDC et ACS",
            "thinking": "Réflexion…",
        },
    },
    "pt": {
        "disclaimer": (
            "Apenas conscientização educativa — o ChatVivia não faz diagnósticos médicos nem substitui uma consulta. "
            "Procure sempre um profissional de saúde."
        ),
        "emergency": (
            "**Por favor, procure atendimento médico de emergência imediatamente.**\n\n"
            "Os sintomas descritos exigem avaliação médica presencial urgente. Ligue para o serviço de emergência local "
            "(como **192 / SAMU**, **112** ou **911**) ou vá ao pronto-socorro mais próximo."
        ),
        "greeting_guided": (
            "Olá e bem-vinda ao **ChatVivia**, seu assistente de conscientização e apoio em oncologia feminina.\n\n"
            "Posso guiá-la em uma **verificação privada de 5 perguntas** sobre idade, histórico familiar, histórico reprodutivo, "
            "estilo de vida e sintomas, e depois compartilhar orientações preventivas e fontes confiáveis.\n\n"
            "*Sua sessão fica apenas na memória temporária e nunca é salva em disco. Apenas educação em saúde, não diagnóstico.*"
        ),
        "greeting_free": (
            "Olá e bem-vinda ao **ChatVivia**. Pergunte o que quiser sobre **câncer de mama, colo do útero, ovário ou endométrio**, "
            "sinais de alerta e exames preventivos."
        ),
        "steps": {
            "age": (
                "Primeiro, qual é a sua **idade** (ou faixa etária)?",
                [("Menos de 25", "Tenho 22 anos"), ("25–39", "Tenho 32 anos"), ("40–49", "Tenho 44 anos"), ("50–64", "Tenho 56 anos"), ("65+", "Tenho 68 anos")],
            ),
            "family_history": (
                "Você tem **histórico familiar** de câncer de mama, ovário, útero ou colo do útero (ou BRCA/síndrome de Lynch)?",
                [
                    ("Sem histórico familiar", "Sem histórico familiar de câncer"),
                    ("Câncer de mama na família", "Minha mãe ou irmã teve câncer de mama"),
                    ("Câncer de ovário / útero", "Histórico familiar de câncer de ovário ou útero"),
                    ("BRCA / síndrome de Lynch", "BRCA ou síndrome de Lynch na família"),
                    ("Não tenho certeza", "Não tenho certeza sobre meu histórico familiar"),
                ],
            ),
            "reproductive_history": (
                "Sobre seu **histórico menstrual e reprodutivo**, você está na pré- ou pós-menopausa e com o exame preventivo (Papanicolau/HPV) em dia?",
                [
                    ("Pré-menopausa, exames em dia", "Pré-menopausa e exames preventivos em dia"),
                    ("Pré-menopausa, exames atrasados", "Pré-menopausa e exames atrasados"),
                    ("Pós-menopausa", "Estou na pós-menopausa"),
                    ("Prefiro pular", "Prefiro pular esta pergunta"),
                ],
            ),
            "lifestyle": (
                "Há algum fator de **estilo de vida** que gostaria de informar (tabagismo, álcool, atividade física)?",
                [
                    ("Não fumante, ativa", "Não fumante, exercícios regulares"),
                    ("Fumante atual", "Fumo atualmente"),
                    ("Uso regular de álcool", "Consumo álcool regularmente"),
                    ("Pouca atividade física", "Estilo de vida sedentário"),
                    ("Prefiro pular", "Sem fatores específicos"),
                ],
            ),
            "symptoms": (
                "Por fim, você apresenta algum **sintoma novo ou persistente** (nódulo na mama, sangramento vaginal incomum, inchaço abdominal persistente, dor pélvica ou nenhum)?",
                [
                    ("Sem sintomas atuais", "Sem sintomas atuais, apenas buscando prevenção"),
                    ("Nódulo na mama / mamilo", "Notei um novo nódulo na mama"),
                    ("Sangramento vaginal incomum", "Estou com sangramento vaginal incomum"),
                    ("Inchaço persistente / dor pélvica", "Tenho inchaço persistente e dor pélvica"),
                    ("Corrimento incomum", "Tenho corrimento vaginal incomum"),
                ],
            ),
        },
        "post_replies": [
            ("Perguntas para o médico", "Quais perguntas devo fazer ao meu médico na consulta?"),
            ("Sinais de câncer de mama", "Quais são os sinais iniciais e exames para câncer de mama?"),
            ("Preventivo cervical e HPV", "Explique o exame preventivo do colo do útero e HPV"),
            ("Sinais de ovário e útero", "Quais são os sinais de alerta de câncer de ovário e útero?"),
        ],
        "risk": {
            "low": ("Conscientização Preventiva de Rotina", "Nenhum sinal de alerta prioritário foi identificado. Manter os exames preventivos em dia é ótimo."),
            "moderate": ("Acompanhamento Médico Recomendado", "Você compartilhou alguns sintomas ou fatores que valem conversar com seu médico ou ginecologista."),
            "high": ("Avaliação Médica Rápida Recomendada", "Alguns sinais compartilhados merecem avaliação médica rápida. Muitas causas são benignas, mas checar cedo traz tranquilidade."),
        },
        "ui": {
            "subtitle": "Conscientização Precoce, Orientação de Sintomas e Educação Preventiva",
            "privacy_pill": "🔒 Privado · Não salvo",
            "erase_btn": "Apagar e Reiniciar",
            "disclaimer_prefix": "Apenas fins educativos:",
            "disclaimer_body": "ChatVivia não faz diagnósticos nem substitui um médico. Em sintomas urgentes, procure atendimento imediato.",
            "step_prefix": "Verificação · Passo",
            "of": "de",
            "skip_free": "Ir para perguntas livres",
            "placeholder": "Digite sua resposta ou faça uma pergunta…",
            "send": "Enviar",
            "start_session": "Iniciar Sessão",
            "guided_btn": "Verificação em 5 Passos",
            "free_btn": "Perguntar Livremente",
            "signal_title": "Sinal de Conscientização",
            "signal_pending": "Pendente",
            "signal_headline_default": "Complete a verificação ou relate sintomas",
            "signal_summary_default": "Suas orientações preventivas não diagnósticas aparecerão aqui.",
            "noted_factors": "Fatores Observados",
            "screening_notes": "Notas de Rastreamento",
            "guides_title": "Guias Confiáveis de Saúde Pública",
            "guides_caption": "Curadoria da OMS, NHS, CDC e ACS",
            "thinking": "Pensando…",
        },
    },
    "it": {
        "disclaimer": (
            "Solo sensibilizzazione educativa — ChatVivia non fornisce diagnosi mediche né sostituisce il medico. "
            "Consulta sempre un professionista sanitario qualificato."
        ),
        "emergency": (
            "**Richiedi immediatamente assistenza medica d'urgenza.**\n\n"
            "I sintomi descritti richiedono una valutazione medica urgente. Chiama il **112** o recati al pronto soccorso più vicino."
        ),
        "greeting_guided": (
            "Ciao e benvenuta su **ChatVivia**, il tuo assistente di sensibilizzazione e supporto in oncologia femminile.\n\n"
            "Posso guidarti in un breve **percorso privato in 5 domande** (età, storia familiare, storia riproduttiva, "
            "stile di vita e sintomi) per offrirti indicazioni preventive e risorse affidabili.\n\n"
            "*La sessione resta solo in memoria temporanea e non viene salvata. Solo educazione sanitaria, mai diagnosi.*"
        ),
        "greeting_free": (
            "Ciao e benvenuta su **ChatVivia**. Chiedimi informazioni su **tumore al seno, cervice, ovaio o endometrio**, "
            "segnali precoci e screening preventivi."
        ),
        "steps": {
            "age": (
                "Per iniziare, qual è la tua **età** (o fascia d'età)?",
                [("Sotto i 25", "Ho 22 anni"), ("25–39", "Ho 32 anni"), ("40–49", "Ho 44 anni"), ("50–64", "Ho 56 anni"), ("65+", "Ho 68 anni")],
            ),
            "family_history": (
                "Hai una **storia familiare** di tumore al seno, ovaio, utero o cervice (o BRCA/sindrome di Lynch)?",
                [
                    ("Nessuna storia familiare", "Nessuna storia familiare di tumore"),
                    ("Tumore al seno in famiglia", "Mia madre o sorella ha avuto un tumore al seno"),
                    ("Tumore ovaio / utero", "Storia familiare di tumore all'ovaio o all'utero"),
                    ("BRCA / sindrome di Lynch", "BRCA o sindrome di Lynch in famiglia"),
                    ("Non sono sicura", "Non sono sicura della mia storia familiare"),
                ],
            ),
            "reproductive_history": (
                "Riguardo alla tua **storia mestruale e riproduttiva**, sei in pre- o post-menopausa e aggiornata con Pap test/HPV?",
                [
                    ("Pre-menopausa, screening regolari", "Pre-menopausa e Pap test aggiornato"),
                    ("Pre-menopausa, screening in ritardo", "Pre-menopausa e screening in ritardo"),
                    ("Post-menopausa", "Sono in post-menopausa"),
                    ("Preferisco saltare", "Preferisco saltare questa domanda"),
                ],
            ),
            "lifestyle": (
                "Ci sono fattori di **stile di vita** da considerare (fumo, alcol, attività fisica)?",
                [
                    ("Non fumatrice, attiva", "Non fumatrice, attività fisica regolare"),
                    ("Fumatrice attuale", "Fumo attualmente"),
                    ("Uso regolare di alcol", "Consumo alcol regolarmente"),
                    ("Poca attività fisica", "Stile di vita sedentario"),
                    ("Preferisco saltare", "Nessun fattore specifico"),
                ],
            ),
            "symptoms": (
                "Infine, hai **sintomi nuovi o persistenti** (nodulo al seno, sanguinamento vaginale anomalo, gonfiore persistente, dolore pelvico o nessuno)?",
                [
                    ("Nessun sintomo attuale", "Nessun sintomo attuale, mi informo sulla prevenzione"),
                    ("Nodulo al seno / capezzolo", "Ho notato un nuovo nodulo al seno"),
                    ("Sanguinamento vaginale anomalo", "Ho un sanguinamento vaginale anomalo"),
                    ("Gonfiore persistente / dolore pelvico", "Ho gonfiore persistente e dolore pelvico"),
                    ("Perdite vaginali anomale", "Ho perdite vaginali insolite"),
                ],
            ),
        },
        "post_replies": [
            ("Domande per il medico", "Quali domande posso fare al mio medico durante la visita?"),
            ("Segnali tumore al seno", "Quali sono i segnali precoci e gli screening per il tumore al seno?"),
            ("Screening cervicale e HPV", "Spiega lo screening cervicale e la prevenzione HPV"),
            ("Segnali ovaio e utero", "Quali sono i segnali di allerta per tumore ovarico e uterino?"),
        ],
        "risk": {
            "low": ("Sensibilizzazione Preventiva di Routine", "Non sono emersi segnali prioritari. Restare aggiornata con gli screening di routine è un'ottima abitudine."),
            "moderate": ("Consigliato Confronto Medico", "Hai segnalato alcuni fattori o sintomi che vale la pena discutere con il medico o ginecologo."),
            "high": ("Consigliata Valutazione Medica Rapida", "Alcuni segnali condivisi meritano un controllo medico tempestivo. Molte cause sono benigne, ma verificare presto dà serenità."),
        },
        "ui": {
            "subtitle": "Sensibilizzazione Precoce, Orientamento Sintomi ed Educazione Preventiva",
            "privacy_pill": "🔒 Privato · Non salvato",
            "erase_btn": "Cancella e Riavvia",
            "disclaimer_prefix": "Solo scopo educativo:",
            "disclaimer_body": "ChatVivia non formula diagnosi e non sostituisce un medico. In caso di urgenza, contatta subito il pronto soccorso.",
            "step_prefix": "Percorso · Passo",
            "of": "di",
            "skip_free": "Passa alle domande libere",
            "placeholder": "Scrivi la tua risposta o fai una domanda…",
            "send": "Invia",
            "start_session": "Avvia Sessione",
            "guided_btn": "Percorso in 5 Passi",
            "free_btn": "Chiedi Liberamente",
            "signal_title": "Segnale di Sensibilizzazione",
            "signal_pending": "In attesa",
            "signal_headline_default": "Completa il percorso o condividi sintomi",
            "signal_summary_default": "Qui appariranno indicazioni preventive personalizzate non diagnostiche.",
            "noted_factors": "Fattori Rilevati",
            "screening_notes": "Note sugli Screening",
            "guides_title": "Guide Affidabili di Salute Pubblica",
            "guides_caption": "Fonti OMS, NHS, CDC e ACS",
            "thinking": "Elaborazione…",
        },
    },
    "de": {
        "disclaimer": (
            "Nur zur gesundheitlichen Aufklärung — ChatVivia stellt keine medizinischen Diagnosen und ersetzt "
            "keinen Arztbesuch. Wenden Sie sich bei Beschwerden bitte immer an medizinisches Fachpersonal."
        ),
        "emergency": (
            "**Bitte suchen Sie sofort ärztliche Notfallhilfe auf.**\n\n"
            "Die beschriebenen Beschwerden erfordern eine sofortige medizinische Abklärung. Rufen Sie **112** an "
            "oder suchen Sie umgehend die nächste Notaufnahme auf."
        ),
        "greeting_guided": (
            "Hallo und willkommen bei **ChatVivia**, Ihrer Assistentin für Früherkennung und Aufklärung zu Frauenkrebs.\n\n"
            "Ich führe Sie gern durch einen kurzen, privaten **5-Fragen-Check** (Alter, Familiengeschichte, Zyklus/Menopause, "
            "Lebensstil und Symptome) und teile passende Vorsorgehinweise.\n\n"
            "*Ihre Eingaben bleiben nur temporär im Arbeitsspeicher und werden nie gespeichert. Keine Diagnose — nur Aufklärung.*"
        ),
        "greeting_free": (
            "Hallo und willkommen bei **ChatVivia**. Stellen Sie mir gern Fragen zu **Brust-, Gebärmutterhals-, "
            "Eierstock- oder Gebärmutterkrebs**, Warnzeichen und Vorsorgeuntersuchungen."
        ),
        "steps": {
            "age": (
                "Zunächst: Wie **alt** sind Sie (oder welche Altersgruppe)?",
                [("Unter 25", "Ich bin 22"), ("25–39", "Ich bin 32"), ("40–49", "Ich bin 44"), ("50–64", "Ich bin 56"), ("65+", "Ich bin 68")],
            ),
            "family_history": (
                "Gibt es in Ihrer **Familie** Fälle von Brust-, Eierstock-, Gebärmutter- oder Gebärmutterhalskrebs (oder BRCA/Lynch-Syndrom)?",
                [
                    ("Keine bekannte Familiengeschichte", "Keine bekannte Familiengeschichte von Krebs"),
                    ("Brustkrebs in der Familie", "Meine Mutter oder Schwester hatte Brustkrebs"),
                    ("Eierstock- / Gebärmutterkrebs", "Familiengeschichte von Eierstock- oder Gebärmutterkrebs"),
                    ("BRCA / Lynch-Syndrom", "BRCA oder Lynch-Syndrom in der Familie"),
                    ("Unsicher", "Ich bin mir unsicher"),
                ],
            ),
            "reproductive_history": (
                "Zu Ihrer **Menstruations- und Vorsorgegeschichte**: Sind Sie vor oder nach den Wechseljahren und auf dem aktuellen Stand bei Pap/HPV-Tests?",
                [
                    ("Vor Wechseljahren, Vorsorge aktuell", "Vor den Wechseljahren, Vorsorge aktuell"),
                    ("Vor Wechseljahren, Vorsorge überfällig", "Vor den Wechseljahren, Vorsorge überfällig"),
                    ("Nach den Wechseljahren", "Ich bin nach den Wechseljahren (postmenopausal)"),
                    ("Überspringen", "Möchte ich überspringen"),
                ],
            ),
            "lifestyle": (
                "Gibt es **Lebensstilfaktoren**, die berücksichtigt werden sollen (Rauchen, Alkohol, Bewegung)?",
                [
                    ("Nichtraucherin, aktiv", "Nichtraucherin, regelmäßige Bewegung"),
                    ("Rauche aktuell", "Ich rauche aktuell"),
                    ("Regelmäßiger Alkoholkonsum", "Regelmäßiger Alkoholkonsum"),
                    ("Wenig Bewegung", "Überwiegend sitzender Lebensstil"),
                    ("Überspringen", "Keine besonderen Angaben"),
                ],
            ),
            "symptoms": (
                "Haben Sie aktuell **neue oder anhaltende Symptome** (z. B. Knoten in der Brust, ungewöhnliche vaginale Blutungen, anhaltendes Völlegefühl/Blähbauch, Unterbauchschmerzen oder keine)?",
                [
                    ("Keine aktuellen Symptome", "Keine aktuellen Symptome, nur zur Vorsorge"),
                    ("Knoten in der Brust", "Ich habe einen neuen Knoten in der Brust bemerkt"),
                    ("Ungewöhnliche vaginale Blutung", "Ich habe ungewöhnliche vaginale Blutungen"),
                    ("Anhaltender Blähbauch / Beckenschmerz", "Ich habe anhaltende Blähungen und Beckenschmerzen"),
                    ("Ungewöhnlicher Ausfluss", "Ich habe ungewöhnlichen vaginalen Ausfluss"),
                ],
            ),
        },
        "post_replies": [
            ("Fragen für den Arzttermin", "Welche Fragen sollte ich meiner Ärztin beim Termin stellen?"),
            ("Brustkrebs-Warnzeichen", "Erkläre Warnzeichen und Früherkennung bei Brustkrebs"),
            ("Gebärmutterhals & HPV", "Erkläre Pap-Test, HPV-Test und Impfung"),
            ("Eierstock- & Gebärmutterzeichen", "Was sind Warnzeichen für Eierstock- und Gebärmutterkrebs?"),
        ],
        "risk": {
            "low": ("Routinemäßige Vorsorge-Aufklärung", "Es wurden keine dringenden Warnzeichen erkannt. Regelmäßige Vorsorgeuntersuchungen sind ein starker Schutz."),
            "moderate": ("Ärztliche Rücksprache Empfohlen", "Einige Angaben oder Symptome sollten Sie bei Gelegenheit ärztlich oder gynäkologisch besprechen."),
            "high": ("Zeitnahe Ärztliche Abklärung Empfohlen", "Einige der genannten Symptome sollten zeitnah ärztlich abgeklärt werden. Viele Ursachen sind gutartig — frühe Klarheit beruhigt."),
        },
        "ui": {
            "subtitle": "Früherkennung, Symptom-Orientierung & Gesundheitsaufklärung für Frauen",
            "privacy_pill": "🔒 Privat · Nicht gespeichert",
            "erase_btn": "Löschen & Neustart",
            "disclaimer_prefix": "Nur zur Aufklärung:",
            "disclaimer_body": "ChatVivia stellt keine Diagnosen und ersetzt keine Ärztin. Bei akuten Beschwerden sofort medizinische Hilfe suchen.",
            "step_prefix": "Aufklärungs-Check · Schritt",
            "of": "von",
            "skip_free": "Zu freien Fragen wechseln",
            "placeholder": "Antwort eingeben oder Frage stellen…",
            "send": "Senden",
            "start_session": "Sitzung starten",
            "guided_btn": "5-Schritte-Check",
            "free_btn": "Frei fragen",
            "signal_title": "Aufklärungs-Signal",
            "signal_pending": "Ausstehend",
            "signal_headline_default": "Check abschließen oder Symptome teilen",
            "signal_summary_default": "Hier erscheinen Ihre persönlichen Vorsorgehinweise ohne Diagnose.",
            "noted_factors": "Erfasste Faktoren",
            "screening_notes": "Vorsorgehinweise",
            "guides_title": "Vertrauenswürdige Gesundheitsquellen",
            "guides_caption": "Kuratiert von WHO, NHS, CDC und ACS",
            "thinking": "Denkt nach…",
        },
    },
    "sr": {
        "disclaimer": (
            "Samo u edukativne svrhe — ChatVivia ne postavlja medicinske dijagnoze niti zamenjuje lekara. "
            "Za sve simptome i lične savete obavezno se obratite lekaru ili ginekologu."
        ),
        "emergency": (
            "**Molimo vas da odmah potražite hitnu medicinsku pomoć.**\n\n"
            "Simptomi koje opisujete (veoma obilno krvarenje, jak iznenadni bol, bol u grudima, otežano disanje ili nesvestica) "
            "zahtevaju hitan pregled. Pozovite **194** / **112** ili odmah idite u najbližu hitnu službu."
        ),
        "greeting_guided": (
            "Zdravo i dobrodošli u **ChatVivia**, vašeg asistenta za ranu svest i podršku u ženskoj onkologiji.\n\n"
            "Mogu vas provesti kroz kratku, privatnu **proveru od 5 pitanja** (godine, porodična istorija, reproduktivno zdravlje, "
            "životne navike i simptomi), a zatim podeliti preporuke za preventivne preglede i pouzdane izvore.\n\n"
            "*Razgovor se čuva samo privremeno u memoriji i nikada se ne snima na disk. Samo edukacija, bez postavljanja dijagnoza.*"
        ),
        "greeting_free": (
            "Zdravo i dobrodošli u **ChatVivia**. Pitajte sve o **raku dojke, grlića materice, jajnika ili materice**, "
            "ranim znacima upozorenja i preventivnim pregledima."
        ),
        "steps": {
            "age": (
                "Prvo, koliko imate **godina** (ili koja je vaša starosna grupa)?",
                [("Ispod 25", "Imam 22 godine"), ("25–39", "Imam 32 godine"), ("40–49", "Imam 44 godine"), ("50–64", "Imam 56 godina"), ("65+", "Imam 68 godina")],
            ),
            "family_history": (
                "Hvala. Da li u **porodici** imate istoriju raka dojke, jajnika, materice ili grlića materice (ili BRCA/Linčov sindrom)?",
                [
                    ("Nema porodične istorije", "Nemam poznatu porodičnu istoriju raka"),
                    ("Rak dojke u porodici", "Moja majka ili sestra je imala rak dojke"),
                    ("Rak jajnika / materice", "Porodična istorija raka jajnika ili materice"),
                    ("BRCA / Linčov sindrom", "BRCA ili Linčov sindrom u porodici"),
                    ("Nisam sigurna", "Nisam sigurna u porodičnu istoriju"),
                ],
            ),
            "reproductive_history": (
                "Sledeće, možete li navesti da li ste u **pre- ili postmenopauzi** i da li redovno radite Papanikolau/HPV preglede?",
                [
                    ("Pre menopauze, redovni pregledi", "Pre menopauze i redovno radim Papanikolau"),
                    ("Pre menopauze, kasnim sa pregledom", "Pre menopauze i kasnim sa ginekološkim pregledom"),
                    ("U postmenopauzi sam", "U postmenopauzi sam"),
                    ("Preskoči", "Želim da preskočim ovo pitanje"),
                ],
            ),
            "lifestyle": (
                "Da li postoje **životne navike** koje želite da uzmemo u obzir (pušenje, alkohol, fizička aktivnost)?",
                [
                    ("Nepušač, aktivna", "Nepušač, redovna fizička aktivnost"),
                    ("Pušim", "Trenutno pušim"),
                    ("Redovan alkohol", "Redovno konzumiram alkohol"),
                    ("Malo fizičke aktivnosti", "Uglavnom sedeći način života"),
                    ("Preskoči", "Nema posebnih navika za navođenje"),
                ],
            ),
            "symptoms": (
                "Na kraju, da li trenutno imate neke **nove ili uporne simptome** (npr. kvržica u dojci, neuobičajeno vaginalno krvarenje, uporna nadutost, bol u karlici ili nemate)?",
                [
                    ("Nemam simptome", "Nemam trenutne simptome, informišem se"),
                    ("Kvržica u dojci / promena bradavice", "Primetila sam novu kvržicu u dojci"),
                    ("Neuobičajeno vaginalno krvarenje", "Imam neuobičajeno vaginalno krvarenje"),
                    ("Uporna nadutost / bol u karlici", "Imam upornu nadutost i bol u karlici"),
                    ("Neuobičajen sekret", "Imam neuobičajen vaginalni sekret"),
                ],
            ),
        },
        "post_replies": [
            ("Pitanja za lekara", "Koja pitanja da postavim lekaru na pregledu?"),
            ("Rani znaci raka dojke", "Koji su rani znaci raka dojke i kada se radi mamografija?"),
            ("Papanikolau i HPV", "Objasni skrining grlića materice i HPV vakcinu"),
            ("Znaci raka jajnika i materice", "Koji su znaci upozorenja za rak jajnika i materice?"),
        ],
        "risk": {
            "low": ("Rutinska Preventivna Svest", "Na osnovu unetog nema hitnih znakova upozorenja. Redovni preventivni pregledi su odličan korak."),
            "moderate": ("Savetuje se Razgovor sa Lekarom", "Naveli ste nekoliko simptoma ili faktora o kojima vredi porazgovarati sa lekarom ili ginekologom."),
            "high": ("Preporučen Skoriji Lekarski Pregled", "Neki od navedenih simptoma zaslužuju skoriju procenu lekara. Mnogi bezopasni uzroci daju slične tegobe, a rani pregled donosi mir."),
        },
        "ui": {
            "subtitle": "Rana Svest, Smernice za Simptome i Preventivna Edukacija",
            "privacy_pill": "🔒 Privatno · Ne čuva se",
            "erase_btn": "Obriši i Počni Ponovo",
            "disclaimer_prefix": "Samo edukativne informacije:",
            "disclaimer_body": "ChatVivia ne postavlja dijagnoze i ne zamenjuje lekara. Kod hitnih simptoma odmah potražite medicinsku pomoć.",
            "step_prefix": "Provera svesti · Korak",
            "of": "od",
            "skip_free": "Pređi na slobodna pitanja",
            "placeholder": "Upišite odgovor ili postavite pitanje…",
            "send": "Pošalji",
            "start_session": "Započni Sesiju",
            "guided_btn": "Provera u 5 Koraka",
            "free_btn": "Pitaj Slobodno",
            "signal_title": "Signal Svesti",
            "signal_pending": "Na čekanju",
            "signal_headline_default": "Završite proveru ili opišite simptome",
            "signal_summary_default": "Ovde će se prikazati personalizovane preventivne smernice bez dijagnoze.",
            "noted_factors": "Zabeleženi Faktori",
            "screening_notes": "Preventivni Pregledi",
            "guides_title": "Pouzdani Zdravstveni Vodiči",
            "guides_caption": "Izvori: SZO (WHO), NHS, CDC i ACS",
            "thinking": "Razmišljam…",
        },
    },
    "ar": {
        "disclaimer": (
            "للتوعية والتثقيف الصحي فقط — لا يقدم ChatVivia تشخيصاً طبياً ولا يغني عن استشارة الطبيب المختص."
        ),
        "emergency": (
            "**يرجى طلب الرعاية الطبية الطارئة فوراً.**\n\n"
            "الأعراض التي تصفينها (مثل النزيف الشديد جداً أو الألم المفاجئ الحاد أو ألم الصدر أو الإغماء) تتطلب تقييماً طبياً عاجلاً. "
            "اتصلي برقم الطوارئ المحلي فوراً أو توجهي إلى أقرب قسم طوارئ."
        ),
        "greeting_guided": (
            "أهلاً بكِ في **ChatVivia**، مساعدتكِ للتوعية المبكرة والدعم في صحة المرأة والأورام.\n\n"
            "يمكنني مرافقتكِ في **فحص توعوي خاص من 5 أسئلة** حول العمر، التاريخ العائلي، التاريخ الإنجابي، نمط الحياة والأعراض، "
            "ثم تقديم إرشادات الفحص الوقائي ومصادر طبية موثوقة.\n\n"
            "*تبقى محادثتكِ في الذاكرة المؤقتة فقط ولا تُحفظ أبداً. التوعية هنا تعليمية وليست تشخيصاً طبياً.*"
        ),
        "greeting_free": (
            "أهلاً بكِ في **ChatVivia**. اسأليني عن **سرطان الثدي، عنق الرحم، المبيض، أو بطانة الرحم**، "
            "العلامات المبكرة، وفحوصات الكشف المبكر."
        ),
        "steps": {
            "age": (
                "أولاً، ما هو **عمركِ** (أو فئتكِ العمرية)؟ يساعد ذلك في تخصيص إرشادات الفحص الوقائي.",
                [("أقل من 25", "عمري 22 سنة"), ("25–39", "عمري 32 سنة"), ("40–49", "عمري 44 سنة"), ("50–64", "عمري 56 سنة"), ("65+", "عمري 68 سنة")],
            ),
            "family_history": (
                "هل يوجد **تاريخ عائلي** لسرطان الثدي أو المبيض أو الرحم أو عنق الرحم (أو طفرات BRCA / متلازمة لينش)؟",
                [
                    ("لا يوجد تاريخ عائلي معروف", "لا يوجد تاريخ عائلي معروف للسرطان"),
                    ("سرطان الثدي في العائلة", "أصيبت والدتي أو أختي بسرطان الثدي"),
                    ("سرطان المبيض أو الرحم", "تاريخ عائلي لسرطان المبيض أو الرحم"),
                    ("BRCA / متلازمة لينش", "يوجد BRCA أو متلازمة لينش في العائلة"),
                    ("غير متأكدة", "لست متأكدة من التاريخ العائلي"),
                ],
            ),
            "reproductive_history": (
                "بخصوص **الدورة الشهرية والتاريخ الإنجابي**، هل أنتِ قبل أم بعد انقطاع الطمث، وهل تلتزمين بفحص عنق الرحم (مسحة عنق الرحم/HPV)؟",
                [
                    ("قبل انقطاع الطمث، الفحوصات منتظمة", "قبل انقطاع الطمث وفحوصات عنق الرحم منتظمة"),
                    ("قبل انقطاع الطمث، الفحوصات متأخرة", "قبل انقطاع الطمث والفحوصات متأخرة"),
                    ("بعد انقطاع الطمث", "أنا في مرحلة ما بعد انقطاع الطمث"),
                    ("تخطي السؤال", "أفضل تخطي هذا السؤال"),
                ],
            ),
            "lifestyle": (
                "هل توجد **عوامل في نمط الحياة** تودين أخذها بالاعتبار (مثل التدخين أو النشاط البدني)؟",
                [
                    ("غير مدخنة، نشيطة", "غير مدخنة وأمارس الرياضة بانتظام"),
                    ("مدخنة حالياً", "أنا مدخنة حالياً"),
                    ("نشاط بدني منخفض", "نمط حياة قليل الحركة"),
                    ("تخطي السؤال", "لا توجد عوامل محددة"),
                ],
            ),
            "symptoms": (
                "أخيراً، هل تعانين حالياً من أي **أعراض جديدة أو مستمرة** (مثل كتلة في الثدي، نزيف مهبلي غير معتاد، انتفاخ مستمر، ألم في الحوض، أو لا توجد أعراض)؟",
                [
                    ("لا توجد أعراض حالياً", "لا توجد أعراض حالياً، أتعلم عن الوقاية"),
                    ("كتلة في الثدي أو تغير بالحلمة", "لاحظت كتلة جديدة في الثدي"),
                    ("نزيف مهبلي غير معتاد", "أعاني من نزيف مهبلي غير معتاد"),
                    ("انتفاخ مستمر / ألم بالحوض", "أعاني من انتفاخ مستمر وألم في الحوض"),
                    ("إفرازات غير معتادة", "أعاني من إفرازات مهبلية غير معتادة"),
                ],
            ),
        },
        "post_replies": [
            ("أسئلة لطبيبتي", "ما الأسئلة التي يُنصح بطرحها على الطبيبة في الموعد؟"),
            ("علامات سرطان الثدي", "أخبريني عن العلامات المبكرة وفحص الماموغرام لسرطان الثدي"),
            ("فحص عنق الرحم وHPV", "اشرحي فحص عنق الرحم والوقاية من فيروس HPV"),
            ("علامات المبيض والرحم", "ما العلامات التحذيرية لسرطان المبيض وبطانة الرحم؟"),
        ],
        "risk": {
            "low": ("توعية وقائية روتينية", "لم تظهر علامات تحذيرية عاجلة بناءً على ما شاركتِه. الالتزام بالفحوصات الدورية خطوة رائعة."),
            "moderate": ("يُنصح بمتابعة طبية", "شاركتِ بعض الأعراض أو العوامل التي تستحق مناقشتها مع طبيبة مختصة."),
            "high": ("يُوصى بفحص طبي قريب", "بعض الأعراض المذكورة تستحق تقييماً طبياً قريباً. كثير من الأسباب تكون حميدة، والفحص المبكر يمنحكِ الطمأنينة."),
        },
        "ui": {
            "subtitle": "التوعية المبكرة وإرشاد الأعراض والتثقيف الوقائي لصحة المرأة",
            "privacy_pill": "🔒 خاص · لا يُحفظ",
            "erase_btn": "مسح وإعادة البدء",
            "disclaimer_prefix": "للتوعية التعليمية فقط:",
            "disclaimer_body": "لا يقدم ChatVivia تشخيصاً طبياً ولا يغني عن الطبيب. في حالات الطوارئ يرجى طلب الرعاية الفورية.",
            "step_prefix": "الفحص التوعوي · الخطوة",
            "of": "من",
            "skip_free": "الانتقال للأسئلة الحرة",
            "placeholder": "اكتبي إجابتكِ أو اسألي عن صحة الثدي أو عنق الرحم أو المبيض أو الرحم…",
            "send": "إرسال",
            "start_session": "بدء جلسة",
            "guided_btn": "فحص من 5 خطوات",
            "free_btn": "اسألي بحرية",
            "signal_title": "مؤشر التوعية",
            "signal_pending": "قيد الانتظار",
            "signal_headline_default": "أكملي الفحص أو شاركي الأعراض",
            "signal_summary_default": "ستظهر هنا إرشادات التوعية الوقائية غير التشخيصية.",
            "noted_factors": "العوامل المسجلة",
            "screening_notes": "ملاحظات الفحص الوقائي",
            "guides_title": "أدلة صحية موثوقة",
            "guides_caption": "مصادر معتمدة من WHO وNHS وCDC وACS",
            "thinking": "جارٍ التفكير…",
        },
    },
    "ja": {
        "disclaimer": (
            "本サービスは健康啓発・情報提供のみを目的としており、医療診断を行うものではありません。"
            "気になる症状がある場合は、必ず医療機関を受診してください。"
        ),
        "emergency": (
            "**直ちに救急医療機関を受診してください。**\n\n"
            "大量の出血、激しい突然の痛み、胸痛、息切れ、失神などの症状は緊急の評価が必要です。"
            "速やかに **119** に連絡するか、最寄りの救急外来を受診してください。"
        ),
        "greeting_guided": (
            "**ChatVivia**へようこそ。女性特有のがん（乳がん・子宮頸がん・卵巣がん・子宮体がん）の早期啓発と予防をサポートするアシスタントです。\n\n"
            "年齢、家族歴、月経・検診歴、生活習慣、症状に関する**5つの簡単な質問**を通して、予防検診の目安と信頼できる公的情報をご案内します。\n\n"
            "*会話内容は一時メモリのみに保持され、保存されません。診断ではなく啓発目的のご案内です。*"
        ),
        "greeting_free": (
            "**ChatVivia**へようこそ。乳がん・子宮頸がん・卵巣がん・子宮体がんの初期サインや検診について、お気軽にご質問ください。"
        ),
        "steps": {
            "age": (
                "まず、現在の**ご年齢**（または年代）を教えてください。",
                [("25歳未満", "22歳です"), ("25–39歳", "32歳です"), ("40–49歳", "44歳です"), ("50–64歳", "56歳です"), ("65歳以上", "68歳です")],
            ),
            "family_history": (
                "ご家族に乳がん・卵巣がん・子宮がん・子宮頸がんの**家族歴**（またはBRCA・リンチ症候群）はありますか？",
                [
                    ("家族歴なし", "がんの家族歴はありません"),
                    ("家族に乳がん", "母または姉妹に乳がんの既往があります"),
                    ("家族に卵巣・子宮がん", "卵巣がんまたは子宮がんの家族歴があります"),
                    ("BRCA / リンチ症候群", "BRCAまたはリンチ症候群の家族歴があります"),
                    ("わからない", "家族歴はわかりません"),
                ],
            ),
            "reproductive_history": (
                "次に、**月経・閉経の状況**や子宮頸がん検診（細胞診・HPV検査）の受診状況を教えてください。",
                [
                    ("閉経前・検診受診済み", "閉経前で子宮頸がん検診は定期的に受けています"),
                    ("閉経前・検診未受診", "閉経前でしばらく検診を受けていません"),
                    ("閉経後", "閉経後です"),
                    ("スキップ", "この質問はスキップします"),
                ],
            ),
            "lifestyle": (
                "**生活習慣**（喫煙・飲酒・運動など）で気になる点はありますか？",
                [
                    ("非喫煙・運動習慣あり", "非喫煙で定期的に運動しています"),
                    ("喫煙あり", "現在喫煙しています"),
                    ("定期的な飲酒", "日常的に飲酒します"),
                    ("運動不足", "運動不足気味です"),
                    ("スキップ", "特記事項なし"),
                ],
            ),
            "symptoms": (
                "最後に、現在**気になる症状**はありますか？（乳房のしこり、不正出血、続くお腹の張り、骨盤痛、または特になし）",
                [
                    ("現在の症状はなし", "症状はなく、予防について知りたいです"),
                    ("乳房のしこり・変化", "乳房に新しいしこりを感じます"),
                    ("不正出血", "不正出血があります"),
                    ("続くお腹の張り・骨盤痛", "お腹の張りと骨盤痛が続いています"),
                    ("おりものの変化", "おりものに変化があります"),
                ],
            ),
        },
        "post_replies": [
            ("医師への質問リスト", "受診時に医師へどのような質問をすればよいですか？"),
            ("乳がんの初期サイン", "乳がんの初期サインとマンモグラフィ検診について教えて"),
            ("子宮頸がん検診とHPV", "子宮頸がん検診とHPV予防について説明して"),
            ("卵巣・子宮体がんのサイン", "卵巣がんや子宮体がんの注意すべきサインは？"),
        ],
        "risk": {
            "low": ("定期的な予防啓発", "現時点で緊急性の高いサインは見つかりませんでした。定期検診の継続が大切です。"),
            "moderate": ("医療機関での相談をおすすめ", "気になる症状や背景因子について、かかりつけ医や婦人科での相談をおすすめします。"),
            "high": ("早めの受診をおすすめ", "共有いただいた症状は早めの医療機関受診が望ましい内容です。良性の原因も多いため、早めの確認が安心につながります。"),
        },
        "ui": {
            "subtitle": "女性のがん早期啓発・症状ガイド・予防教育アシスタント",
            "privacy_pill": "🔒 プライバシー保護・保存なし",
            "erase_btn": "消去してやり直す",
            "disclaimer_prefix": "健康啓発のみ：",
            "disclaimer_body": "ChatViviaは診断を行いません。緊急の症状がある場合は直ちに医療機関を受診してください。",
            "step_prefix": "啓発チェック · ステップ",
            "of": "/",
            "skip_free": "自由質問へ切替",
            "placeholder": "回答やご質問を入力してください…",
            "send": "送信",
            "start_session": "セッション開始",
            "guided_btn": "5ステップチェック",
            "free_btn": "自由に質問",
            "signal_title": "啓発シグナル",
            "signal_pending": "待機中",
            "signal_headline_default": "チェックを完了するか症状を入力してください",
            "signal_summary_default": "年齢や症状に応じた非診断の予防ガイドが表示されます。",
            "noted_factors": "確認された要素",
            "screening_notes": "予防検診の目安",
            "guides_title": "信頼できる公的ガイド",
            "guides_caption": "WHO・NHS・CDC・ACSの公的情報",
            "thinking": "考え中…",
        },
    },
    "hi": {
        "disclaimer": (
            "केवल स्वास्थ्य जागरूकता और शिक्षा के लिए — ChatVivia कोई चिकित्सीय निदान (diagnosis) नहीं करता। "
            "कृपया किसी भी लक्षण के लिए योग्य डॉक्टर से परामर्श लें।"
        ),
        "emergency": (
            "**कृपया तुरंत आपातकालीन चिकित्सा सहायता लें।**\n\n"
            "आप जो लक्षण बता रही हैं (अत्यधिक रक्तस्राव, अचानक तेज दर्द, सीने में दर्द या बेहोशी) उनके लिए तुरंत डॉक्टर को दिखाना ज़रूरी है। "
            "कृपया अपने स्थानीय आपातकालीन नंबर (**112** / **108**) पर कॉल करें या नजदीकी अस्पताल जाएं।"
        ),
        "greeting_guided": (
            "**ChatVivia** में आपका स्वागत है — महिला कैंसर जागरूकता और सहयोग सहायक।\n\n"
            "मैं आपको उम्र, पारिवारिक इतिहास, मासिक धर्म/स्क्रीनिंग, जीवनशैली और लक्षणों से जुड़े **5 सरल निजी प्रश्नों** के माध्यम से "
            "निवारक जांच और विश्वसनीय जानकारी दे सकती हूँ।\n\n"
            "*आपकी बातचीत केवल अस्थायी मेमोरी में रहती है और कभी सेव नहीं होती। यह केवल स्वास्थ्य शिक्षा है, निदान नहीं।*"
        ),
        "greeting_free": (
            "**ChatVivia** में आपका स्वागत है। स्तन, सर्वाइकल, ओवेरियन या यूटेराइन कैंसर के शुरुआती लक्षणों और स्क्रीनिंग के बारे में कुछ भी पूछें।"
        ),
        "steps": {
            "age": (
                "सबसे पहले, आपकी **उम्र** (या आयु वर्ग) क्या है?",
                [("25 से कम", "मेरी उम्र 22 वर्ष है"), ("25–39", "मेरी उम्र 32 वर्ष है"), ("40–49", "मेरी उम्र 44 वर्ष है"), ("50–64", "मेरी उम्र 56 वर्ष है"), ("65+", "मेरी उम्र 68 वर्ष है")],
            ),
            "family_history": (
                "क्या आपके परिवार में स्तन, ओवेरियन, यूटेराइन या सर्वाइकल कैंसर (या BRCA/लिंच सिंड्रोम) का **पारिवारिक इतिहास** है?",
                [
                    ("कोई पारिवारिक इतिहास नहीं", "कैंसर का कोई पारिवारिक इतिहास नहीं है"),
                    ("परिवार में स्तन कैंसर", "मेरी माँ या बहन को स्तन कैंसर हुआ था"),
                    ("ओवेरियन / यूटेराइन कैंसर", "परिवार में ओवेरियन या यूटेराइन कैंसर का इतिहास है"),
                    ("BRCA / लिंच सिंड्रोम", "परिवार में BRCA या लिंच सिंड्रोम ज्ञात है"),
                    ("निश्चित नहीं", "मुझे पारिवारिक इतिहास के बारे में पक्का पता नहीं है"),
                ],
            ),
            "reproductive_history": (
                "क्या आप **मेनोपॉज (रजोनिवृत्ति)** से पहले या बाद में हैं, और क्या आपकी पैप/HPV जांच नियमित है?",
                [
                    ("मेनोपॉज से पहले, जांच नियमित", "मेनोपॉज से पहले और सर्वाइकल जांच नियमित है"),
                    ("मेनोपॉज से पहले, जांच बाकी", "मेनोपॉज से पहले और जांच बाकी है"),
                    ("मेनोपॉज के बाद", "मैं मेनोपॉज के बाद (post-menopausal) हूँ"),
                    ("छोड़ें", "यह प्रश्न छोड़ना चाहती हूँ"),
                ],
            ),
            "lifestyle": (
                "क्या कोई **जीवनशैली कारक** है जिसे ध्यान में रखना चाहिए (धूम्रपान, शराब, शारीरिक गतिविधि)?",
                [
                    ("धूम्रपान नहीं, सक्रिय", "धूम्रपान नहीं करती, नियमित व्यायाम करती हूँ"),
                    ("वर्तमान धूम्रपान", "मैं धूम्रपान करती हूँ"),
                    ("कम शारीरिक गतिविधि", "शारीरिक गतिविधि कम है"),
                    ("छोड़ें", "कोई विशेष बात नहीं"),
                ],
            ),
            "symptoms": (
                "अंत में, क्या आपको अभी कोई **नया या लगातार लक्षण** है (जैसे स्तन में गांठ, असामान्य रक्तस्राव, लगातार पेट फूलना, पेल्विक दर्द या कोई नहीं)?",
                [
                    ("कोई लक्षण नहीं", "अभी कोई लक्षण नहीं है, बस जानकारी चाहिए"),
                    ("स्तन में गांठ या बदलाव", "मैंने स्तन में एक नई गांठ महसूस की है"),
                    ("असामान्य रक्तस्राव", "मुझे असामान्य योनि रक्तस्राव हो रहा है"),
                    ("लगातार पेट फूलना / पेल्विक दर्द", "लगातार पेट फूलना और पेल्विक दर्द है"),
                    ("असामान्य डिस्चार्ज", "असामान्य डिस्चार्ज हो रहा है"),
                ],
            ),
        },
        "post_replies": [
            ("डॉक्टर से पूछने योग्य प्रश्न", "डॉक्टर से मिलने पर मुझे कौन से प्रश्न पूछने चाहिए?"),
            ("स्तन कैंसर के शुरुआती संकेत", "स्तन कैंसर के शुरुआती लक्षण और मैमोग्राम के बारे में बताएं"),
            ("सर्वाइकल स्क्रीनिंग और HPV", "सर्वाइकल कैंसर स्क्रीनिंग और HPV वैक्सीन के बारे में बताएं"),
            ("ओवेरियन और यूटेराइन संकेत", "ओवेरियन और यूटेराइन कैंसर के चेतावनी संकेत क्या हैं?"),
        ],
        "risk": {
            "low": ("नियमित निवारक जागरूकता", "आपकी जानकारी के आधार पर कोई तात्कालिक चेतावनी संकेत नहीं मिला। नियमित जांच जारी रखना बहुत अच्छा कदम है।"),
            "moderate": ("डॉक्टर से परामर्श की सलाह", "आपने जो लक्षण या कारक साझा किए हैं, उन पर डॉक्टर या स्त्री रोग विशेषज्ञ से चर्चा करना उपयोगी रहेगा।"),
            "high": ("शीघ्र डॉक्टरी जांच की सिफारिश", "कुछ लक्षणों की जल्द डॉक्टर से जांच कराना उचित है। कई कारण सामान्य होते हैं, लेकिन समय पर जांच से मन को शांति मिलती है।"),
        },
        "ui": {
            "subtitle": "महिला कैंसर प्रारंभिक जागरूकता, लक्षण मार्गदर्शन और निवारक शिक्षा",
            "privacy_pill": "🔒 निजी · सेव नहीं होता",
            "erase_btn": "मिटाएं और फिर शुरू करें",
            "disclaimer_prefix": "केवल शैक्षिक जागरूकता:",
            "disclaimer_body": "ChatVivia निदान नहीं करता और डॉक्टर का विकल्प नहीं है। आपातकालीन लक्षणों में तुरंत अस्पताल जाएं।",
            "step_prefix": "जागरूकता जांच · चरण",
            "of": "में से",
            "skip_free": "सीधे प्रश्न पूछें",
            "placeholder": "अपना उत्तर लिखें या कोई प्रश्न पूछें…",
            "send": "भेजें",
            "start_session": "सत्र शुरू करें",
            "guided_btn": "5-चरणीय जांच",
            "free_btn": "खुलकर पूछें",
            "signal_title": "जागरूकता संकेत",
            "signal_pending": "प्रतीक्षारत",
            "signal_headline_default": "जांच पूरी करें या लक्षण बताएं",
            "signal_summary_default": "यहाँ आपके लिए निवारक जागरूकता मार्गदर्शन दिखाई देगा।",
            "noted_factors": "दर्ज कारक",
            "screening_notes": "निवारक जांच नोट्स",
            "guides_title": "विश्वसनीय जन-स्वास्थ्य गाइड",
            "guides_caption": "WHO, NHS, CDC और ACS के विश्वसनीय स्रोत",
            "thinking": "सोच रहा है…",
        },
    },
    "el": {
        "disclaimer": (
            "Μόνο για εκπαιδευτική ενημέρωση και ευαισθητοποίηση — το ChatVivia δεν παρέχει ιατρικές διαγνώσεις "
            "ούτε αντικαθιστά τον γιατρό. Συμβουλευτείτε πάντα έναν ειδικό υγείας."
        ),
        "emergency": (
            "**Παρακαλούμε αναζητήστε άμεσα επείγουσα ιατρική βοήθεια.**\n\n"
            "Τα συμπτώματα που περιγράφετε (όπως πολύ έντονη αιμορραγία, ξαφνικός οξύς πόνος, πόνος στο στήθος, "
            "δύσπνοια ή λιποθυμία) απαιτούν άμεση ιατρική αξιολόγηση. Καλέστε το **166** ή το **112** ή μεταβείτε στο πλησιέστερο τμήμα επειγόντων."
        ),
        "greeting_guided": (
            "Γεια σας και καλώς ήρθατε στο **ChatVivia**, τον βοηθό σας για έγκαιρη ενημέρωση και υποστήριξη στη γυναικεία ογκολογία.\n\n"
            "Μπορώ να σας καθοδηγήσω σε έναν σύντομο, ιδιωτικό **έλεγχο ευαισθητοποίησης 5 ερωτήσεων** (ηλικία, οικογενειακό ιστορικό, "
            "αναπαραγωγικό ιστορικό, τρόπος ζωής και συμπτώματα) και να μοιραστώ οδηγίες προληπτικού ελέγχου και αξιόπιστες πηγές.\n\n"
            "*Η συνομιλία μένει μόνο στην προσωρινή μνήμη και δεν αποθηκεύεται ποτέ. Μόνο εκπαίδευση υγείας, όχι ιατρική διάγνωση.*"
        ),
        "greeting_free": (
            "Γεια σας και καλώς ήρθατε στο **ChatVivia**. Ρωτήστε με ό,τι θέλετε για τον **καρκίνο του μαστού, "
            "του τραχήλου της μήτρας, των ωοθηκών ή του ενδομητρίου**, τα πρώιμα σημάδια και τον προληπτικό έλεγχο."
        ),
        "steps": {
            "age": (
                "Αρχικά, ποια είναι η **ηλικία** σας (ή η ηλικιακή σας ομάδα); Αυτό βοηθά στην προσαρμογή των οδηγιών προληπτικού ελέγχου.",
                [("Κάτω από 25", "Είμαι 22 ετών"), ("25–39", "Είμαι 32 ετών"), ("40–49", "Είμαι 44 ετών"), ("50–64", "Είμαι 56 ετών"), ("65+", "Είμαι 68 ετών")],
            ),
            "family_history": (
                "Ευχαριστώ. Υπάρχει **οικογενειακό ιστορικό** καρκίνου μαστού, ωοθηκών, μήτρας ή τραχήλου (ή BRCA / σύνδρομο Lynch);",
                [
                    ("Χωρίς γνωστό οικογενειακό ιστορικό", "Δεν έχω γνωστό οικογενειακό ιστορικό καρκίνου"),
                    ("Καρκίνος μαστού στην οικογένεια", "Η μητέρα ή η αδελφή μου είχε καρκίνο μαστού"),
                    ("Καρκίνος ωοθηκών / μήτρας", "Οικογενειακό ιστορικό καρκίνου ωοθηκών ή μήτρας"),
                    ("BRCA / σύνδρομο Lynch", "Γνωστό BRCA ή σύνδρομο Lynch στην οικογένεια"),
                    ("Δεν είμαι σίγουρη", "Δεν είμαι σίγουρη για το οικογενειακό μου ιστορικό"),
                ],
            ),
            "reproductive_history": (
                "Σχετικά με το **εμμηνορρυσιακό και αναπαραγωγικό ιστορικό** σας, βρίσκεστε πριν ή μετά την εμμηνόπαυση και κάνετε τακτικά τεστ Παπ / HPV;",
                [
                    ("Πριν την εμμηνόπαυση, τακτικός έλεγχος", "Πριν την εμμηνόπαυση και κάνω τακτικά τεστ Παπ"),
                    ("Πριν την εμμηνόπαυση, καθυστερημένος έλεγχος", "Πριν την εμμηνόπαυση και έχω καθυστερήσει τον έλεγχο"),
                    ("Μετά την εμμηνόπαυση", "Βρίσκομαι μετά την εμμηνόπαυση"),
                    ("Παράλειψη", "Προτιμώ να παραλείψω αυτή την ερώτηση"),
                ],
            ),
            "lifestyle": (
                "Υπάρχουν **παράγοντες τρόπου ζωής** που θα θέλατε να λάβουμε υπόψη (κάπνισμα, αλκοόλ, φυσική δραστηριότητα);",
                [
                    ("Μη καπνίστρια, ενεργή", "Μη καπνίστρια, τακτική άσκηση"),
                    ("Καπνίζω", "Καπνίζω αυτή τη στιγμή"),
                    ("Τακτική κατανάλωση αλκοόλ", "Καταναλώνω τακτικά αλκοόλ"),
                    ("Χαμηλή φυσική δραστηριότητα", "Κυρίως καθιστικός τρόπος ζωής"),
                    ("Παράλειψη", "Κανένας συγκεκριμένος παράγοντας"),
                ],
            ),
            "symptoms": (
                "Τέλος, έχετε αυτή τη στιγμή κάποιο **νέο ή επίμονο σύμπτωμα** (π.χ. ογκίδιο στον μαστό, ασυνήθιστη κολπική αιμορραγία, επίμονο φούσκωμα, πυελικό πόνο ή κανένα);",
                [
                    ("Κανένα σύμπτωμα τώρα", "Δεν έχω συμπτώματα, ενημερώνομαι για πρόληψη"),
                    ("Ογκίδιο στον μαστό / αλλαγή θηλής", "Παρατήρησα ένα νέο ογκίδιο στον μαστό"),
                    ("Ασυνήθιστη κολπική αιμορραγία", "Έχω ασυνήθιστη κολπική αιμορραγία"),
                    ("Επίμονο φούσκωμα / πυελικός πόνος", "Έχω επίμονο φούσκωμα και πυελικό πόνο"),
                    ("Ασυνήθιστες κολπικές εκκρίσεις", "Έχω ασυνήθιστες κολπικές εκκρίσεις"),
                ],
            ),
        },
        "post_replies": [
            ("Ερωτήσεις για τον γιατρό μου", "Τι ερωτήσεις να κάνω στον γιατρό μου στο ραντεβού;"),
            ("Πρώιμα σημάδια καρκίνου μαστού", "Ποια είναι τα πρώιμα σημάδια και η μαστογραφία για τον καρκίνο μαστού;"),
            ("Τεστ Παπ & HPV", "Εξήγησε τον προληπτικό έλεγχο τραχήλου μήτρας και το εμβόλιο HPV"),
            ("Σημάδια ωοθηκών & μήτρας", "Ποια είναι τα προειδοποιητικά σημάδια καρκίνου ωοθηκών και μήτρας;"),
        ],
        "risk": {
            "low": ("Τακτική Προληπτική Ενημέρωση", "Δεν εντοπίστηκαν επείγοντα προειδοποιητικά σημάδια. Ο τακτικός προληπτικός έλεγχος είναι εξαιρετικό βήμα."),
            "moderate": ("Συνιστάται Ιατρική Συζήτηση", "Μοιραστήκατε ορισμένους παράγοντες ή συμπτώματα που αξίζει να συζητήσετε με τον γιατρό ή γυναικολόγο σας."),
            "high": ("Συνιστάται Έγκαιρος Ιατρικός Έλεγχος", "Ορισμένα συμπτώματα που αναφέρατε αξίζουν άμεση αξιολόγηση από ιατρό. Πολλές αιτίες είναι καλοήθεις και ο έγκαιρος έλεγχος προσφέρει ηρεμία."),
        },
        "ui": {
            "subtitle": "Έγκαιρη Ενημέρωση, Καθοδήγηση Συμπτωμάτων & Προληπτική Εκπαίδευση",
            "privacy_pill": "🔒 Ιδιωτικό · Δεν αποθηκεύεται",
            "erase_btn": "Διαγραφή & Επανεκκίνηση",
            "disclaimer_prefix": "Μόνο για εκπαιδευτική ενημέρωση:",
            "disclaimer_body": "Το ChatVivia δεν κάνει διαγνώσεις και δεν αντικαθιστά τον γιατρό. Σε επείγοντα συμπτώματα αναζητήστε άμεσα ιατρική βοήθεια.",
            "step_prefix": "Έλεγχος Ενημέρωσης · Βήμα",
            "of": "από",
            "skip_free": "Μετάβαση σε ελεύθερες ερωτήσεις",
            "placeholder": "Γράψτε την απάντησή σας ή κάντε μια ερώτηση…",
            "send": "Αποστολή",
            "start_session": "Έναρξη Συνεδρίας",
            "guided_btn": "Έλεγχος 5 Βημάτων",
            "free_btn": "Ελεύθερη Ερώτηση",
            "signal_title": "Ένδειξη Ενημέρωσης",
            "signal_pending": "Σε αναμονή",
            "signal_headline_default": "Ολοκληρώστε τον έλεγχο ή αναφέρετε συμπτώματα",
            "signal_summary_default": "Εδώ θα εμφανιστούν εξατομικευμένες μη διαγνωστικές οδηγίες πρόληψης.",
            "noted_factors": "Καταγεγραμμένοι Παράγοντες",
            "screening_notes": "Οδηγίες Προληπτικού Ελέγχου",
            "guides_title": "Αξιόπιστοι Οδηγοί Δημόσιας Υγείας",
            "guides_caption": "Πηγές από ΠΟΥ (WHO), NHS, CDC και ACS",
            "thinking": "Σκέφτεται…",
        },
    },
    "tr": {
        "disclaimer": (
            "Yalnızca eğitim ve farkındalık amaçlıdır — ChatVivia tıbbi tanı koymaz ve doktorun yerini almaz. "
            "Herhangi bir belirti için mutlaka bir sağlık uzmanına başvurun."
        ),
        "emergency": (
            "**Lütfen derhal acil tıbbi yardım alın.**\n\n"
            "Tarif ettiğiniz belirtiler acil değerlendirme gerektirir. Hemen **112**'yi arayın veya en yakın acil servise başvurun."
        ),
        "greeting_guided": (
            "**ChatVivia**'ya hoş geldiniz — kadın onkolojisi erken farkındalık ve destek asistanınız.\n\n"
            "Yaş, aile öyküsü, üreme öyküsü, yaşam tarzı ve belirtiler hakkında kısa ve gizli **5 soruluk bir farkındalık kontrolü** ile "
            "size koruyucu tarama rehberliği ve güvenilir kaynaklar sunabilirim.\n\n"
            "*Oturumunuz yalnızca geçici bellekte tutulur ve asla kaydedilmez. Tıbbi tanı değil, yalnızca sağlık eğitimidir.*"
        ),
        "greeting_free": (
            "**ChatVivia**'ya hoş geldiniz. **Meme, rahim ağzı, yumurtalık veya rahim kanseri** erken belirtileri ve taramaları hakkında dilediğinizi sorabilirsiniz."
        ),
        "steps": {
            "age": (
                "Öncelikle **yaşınız** (veya yaş aralığınız) nedir?",
                [("25 altı", "22 yaşındayım"), ("25–39", "32 yaşındayım"), ("40–49", "44 yaşındayım"), ("50–64", "56 yaşındayım"), ("65+", "68 yaşındayım")],
            ),
            "family_history": (
                "Ailenizde meme, yumurtalık, rahim veya rahim ağzı kanseri (veya BRCA / Lynch sendromu) **aile öyküsü** var mı?",
                [
                    ("Bilinen aile öyküsü yok", "Ailemde bilinen kanser öyküsü yok"),
                    ("Ailede meme kanseri", "Annemde veya kız kardeşimde meme kanseri vardı"),
                    ("Yumurtalık / rahim kanseri", "Ailemde yumurtalık veya rahim kanseri öyküsü var"),
                    ("BRCA / Lynch sendromu", "Ailemde BRCA veya Lynch sendromu var"),
                    ("Emin değilim", "Aile öykümden emin değilim"),
                ],
            ),
            "reproductive_history": (
                "Menopoz öncesi mi yoksa **menopoz sonrası** dönemde misiniz ve düzenli Pap smear / HPV taraması yaptırıyor musunuz?",
                [
                    ("Menopoz öncesi, taramalar düzenli", "Menopoz öncesi ve taramalarım düzenli"),
                    ("Menopoz öncesi, tarama gecikmiş", "Menopoz öncesi ve taramam gecikti"),
                    ("Menopoz sonrası", "Menopoz sonrası dönemdeyım"),
                    ("Atla", "Bu soruyu atlamak istiyorum"),
                ],
            ),
            "lifestyle": (
                "Göz önünde bulundurmamızı istediğiniz **yaşam tarzı faktörleri** var mı (sigara, alkol, fiziksel aktivite)?",
                [
                    ("Sigara kullanmıyorum, aktifim", "Sigara kullanmıyorum, düzenli egzersiz yapıyorum"),
                    ("Sigara kullanıyorum", "Şu anda sigara kullanıyorum"),
                    ("Düzenli alkol kullanımı", "Düzenli alkol kullanıyorum"),
                    ("Düşük fiziksel aktivite", "Çoğunlukla hareketsiz yaşam"),
                    ("Atla", "Belirtmek istediğim faktör yok"),
                ],
            ),
            "symptoms": (
                "Son olarak, şu anda **yeni veya geçmeyen bir belirtiniz** var mı (memede kitle, olağandışı vajinal kanama, geçmeyen şişkinlik, pelvik ağrı veya yok)?",
                [
                    ("Şu an belirti yok", "Şu an belirtim yok, bilgi almak istiyorum"),
                    ("Memede kitle / meme ucu değişikliği", "Mememde yeni bir kitle fark ettim"),
                    ("Olağandışı vajinal kanama", "Olağandışı vajinal kanamam var"),
                    ("Geçmeyen şişkinlik / pelvik ağrı", "Geçmeyen şişkinlik ve pelvik ağrım var"),
                    ("Olağandışı akıntı", "Olağandışı vajinal akıntım var"),
                ],
            ),
        },
        "post_replies": [
            ("Doktoruma soracağım sorular", "Doktor randevumda hangi soruları sormalıyım?"),
            ("Meme kanseri erken belirtileri", "Meme kanserinin erken belirtileri ve mamografi hakkında bilgi ver"),
            ("Rahim ağzı taraması ve HPV", "Pap smear, HPV testi ve aşısı hakkında bilgi ver"),
            ("Yumurtalık ve rahim belirtileri", "Yumurtalık ve rahim kanserinin uyarı işaretleri nelerdir?"),
        ],
        "risk": {
            "low": ("Rutin Koruyucu Farkındalık", "Paylaştıklarınıza göre acil bir uyarı işareti görülmedi. Düzenli taramalara devam etmek harika bir adımdır."),
            "moderate": ("Doktor Görüşmesi Önerilir", "Paylaştığınız bazı belirti veya faktörleri bir doktor ya da jinekologla görüşmeniz faydalı olacaktır."),
            "high": ("Kısa Sürede Tıbbi Değerlendirme Önerilir", "Paylaştığınız bazı belirtiler bir sağlık uzmanı tarafından değerlendirilmelidir. Birçok neden iyi huyludur; erken kontrol huzur verir."),
        },
        "ui": {
            "subtitle": "Kadın Onkolojisinde Erken Farkındalık, Belirti Rehberliği & Koruyucu Eğitim",
            "privacy_pill": "🔒 Gizli · Kaydedilmez",
            "erase_btn": "Sil ve Yeniden Başla",
            "disclaimer_prefix": "Yalnızca eğitim amaçlı:",
            "disclaimer_body": "ChatVivia tanı koymaz ve doktorun yerini almaz. Acil durumlarda derhal tıbbi yardım alın.",
            "step_prefix": "Farkındalık Kontrolü · Adım",
            "of": "/",
            "skip_free": "Serbest sorulara geç",
            "placeholder": "Yanıtınızı yazın veya bir soru sorun…",
            "send": "Gönder",
            "start_session": "Oturum Başlat",
            "guided_btn": "5 Adımlı Kontrol",
            "free_btn": "Serbestçe Sor",
            "signal_title": "Farkındalık Sinyali",
            "signal_pending": "Bekliyor",
            "signal_headline_default": "Kontrolü tamamlayın veya belirti paylaşın",
            "signal_summary_default": "Tanı içermeyen kişisel tarama hatırlatmaları burada görünür.",
            "noted_factors": "Kaydedilen Faktörler",
            "screening_notes": "Koruyucu Tarama Notları",
            "guides_title": "Güvenilir Halk Sağlığı Rehberleri",
            "guides_caption": "DSÖ (WHO), NHS, CDC ve ACS kaynakları",
            "thinking": "Düşünüyor…",
        },
    },
    "ur": {
        "disclaimer": (
            "صرف تعلیمی آگاہی کے لیے — ChatVivia طبی تشخیص نہیں کرتا اور نہ ہی ڈاکٹر کا متبادل ہے۔ "
            "کسی بھی علامت کے لیے مستند ڈاکٹر سے مشورہ کریں۔"
        ),
        "emergency": (
            "**براہ کرم فوری ہنگامی طبی امداد حاصل کریں۔**\n\n"
            "آپ جو علامات بتا رہی ہیں ان کے لیے فوری طبی معائنہ ضروری ہے۔ فوراً اپنے مقامی ایمرجنسی نمبر (**1122** / **911**) پر کال کریں یا قریبی ہسپتال جائیں۔"
        ),
        "greeting_guided": (
            "**ChatVivia** میں خوش آمدید — خواتین کے کینسر سے متعلق ابتدائی آگاہی اور رہنمائی کی اسسٹنٹ۔\n\n"
            "میں آپ کو عمر، خاندانی تاریخ، ماہواری/اسکریننگ، طرزِ زندگی اور علامات کے بارے میں **5 آسان نجی سوالات** کے ذریعے "
            "بچاؤ کی رہنمائی اور مستند وسائل فراہم کر سکتی ہوں۔\n\n"
            "*آپ کی گفتگو صرف عارضی میموری میں رہتی ہے اور کبھی محفوظ نہیں کی جاتی۔ یہ صرف آگاہی ہے، طبی تشخیص نہیں۔*"
        ),
        "greeting_free": (
            "**ChatVivia** میں خوش آمدید۔ چھاتی، سروائیکل، اوویرین یا رحم کے کینسر کی ابتدائی علامات اور اسکریننگ کے بارے میں کچھ بھی پوچھیں۔"
        ),
        "steps": {
            "age": (
                "سب سے پہلے، آپ کی **عمر** (یا عمر کا گروپ) کیا ہے؟",
                [("25 سے کم", "میری عمر 22 سال ہے"), ("25–39", "میری عمر 32 سال ہے"), ("40–49", "میری عمر 44 سال ہے"), ("50–64", "میری عمر 56 سال ہے"), ("65+", "میری عمر 68 سال ہے")],
            ),
            "family_history": (
                "کیا آپ کے خاندان میں چھاتی، اوویرین، رحم یا سروائیکل کینسر (یا BRCA / لنچ سنڈروم) کی **خاندانی تاریخ** ہے؟",
                [
                    ("کوئی خاندانی تاریخ نہیں", "خاندان میں کینسر کی کوئی معلوم تاریخ نہیں"),
                    ("خاندان میں بریسٹ کینسر", "میری والدہ یا بہن کو بریسٹ کینسر ہوا تھا"),
                    ("اوویرین / رحم کا کینسر", "خاندان میں اوویرین یا رحم کے کینسر کی تاریخ ہے"),
                    ("BRCA / لنچ سنڈروم", "خاندان میں BRCA یا لنچ سنڈروم ہے"),
                    ("یقین نہیں", "مجھے خاندانی تاریخ کا پختہ علم نہیں"),
                ],
            ),
            "reproductive_history": (
                "کیا آپ **مینوپاز** سے پہلے ہیں یا بعد میں، اور کیا آپ باقاعدہ پیپ اسمیئر / HPV ٹیسٹ کرواتی ہیں؟",
                [
                    ("مینوپاز سے پہلے، اسکریننگ باقاعدہ", "مینوپاز سے پہلے اور اسکریننگ باقاعدہ ہے"),
                    ("مینوپاز سے پہلے، اسکریننگ باقی", "مینوپاز سے پہلے اور اسکریننگ باقی ہے"),
                    ("مینوپاز کے بعد", "میں مینوپاز کے بعد ہوں"),
                    ("چھوڑ دیں", "یہ سوال چھوڑنا چاہتی ہوں"),
                ],
            ),
            "lifestyle": (
                "کیا طرزِ زندگی کا کوئی پہلو ہے جسے مدنظر رکھنا چاہیے (تمباکو نوشی، ورزش وغیرہ)؟",
                [
                    ("تمباکو نوشی نہیں، متحرک", "تمباکو نوشی نہیں کرتی، باقاعدہ ورزش کرتی ہوں"),
                    ("تمباکو نوشی کرتی ہوں", "میں تمباکو نوشی کرتی ہوں"),
                    ("کم جسمانی سرگرمی", "جسمانی سرگرمی کم ہے"),
                    ("چھوڑ دیں", "کوئی خاص بات نہیں"),
                ],
            ),
            "symptoms": (
                "آخر میں، کیا آپ کو اس وقت کوئی **نئی یا مسلسل علامت** ہے (مثلاً چھاتی میں گلٹی، غیر معمولی خون آنا، مسلسل پیٹ پھولنا، پیڑو میں درد یا کوئی نہیں)؟",
                [
                    ("کوئی علامت نہیں", "ابھی کوئی علامت نہیں، صرف آگاہی چاہیے"),
                    ("چھاتی میں گلٹی یا تبدیلی", "مجھے چھاتی میں ایک نئی گلٹی محسوس ہوئی ہے"),
                    ("غیر معمولی خون آنا", "مجھے غیر معمولی اندامِ نہانی سے خون آ رہا ہے"),
                    ("مسلسل پیٹ پھولنا / پیڑو میں درد", "مسلسل پیٹ پھولنا اور پیڑو میں درد ہے"),
                    ("غیر معمولی رطوبت", "غیر معمولی رطوبت آ رہی ہے"),
                ],
            ),
        },
        "post_replies": [
            ("ڈاکٹر سے پوچھنے کے سوالات", "ڈاکٹر سے ملاقات میں مجھے کون سے سوالات پوچھنے چاہئیں؟"),
            ("بریسٹ کینسر کی ابتدائی علامات", "بریسٹ کینسر کی ابتدائی علامات اور میموگرام کے بارے میں بتائیں"),
            ("سروائیکل اسکریننگ اور HPV", "سروائیکل اسکریننگ اور HPV ویکسین کے بارے میں بتائیں"),
            ("اوویرین اور رحم کی علامات", "اوویرین اور رحم کے کینسر کی علامات کیا ہیں؟"),
        ],
        "risk": {
            "low": ("معمول کی حفاظتی آگاہی", "آپ کی معلومات کی بنیاد پر کوئی فوری خطرے کی علامت نہیں ملی۔ باقاعدہ اسکریننگ جاری رکھنا بہترین ہے۔"),
            "moderate": ("ڈاکٹر سے مشورہ تجویز کیا جاتا ہے", "آپ نے جو علامات یا عوامل بتائے ہیں ان پر ڈاکٹر یا گائناکالوجسٹ سے بات کرنا مفید ہے۔"),
            "high": ("فوری طبی معائنہ تجویز کیا جاتا ہے", "کچھ علامات کا جلد ڈاکٹر سے معائنہ کروانا بہتر ہے۔ بہت سی وجوہات معمولی ہوتی ہیں، لیکن بروقت چیک اپ اطمینان دیتا ہے۔"),
        },
        "ui": {
            "subtitle": "خواتین کے کینسر کی ابتدائی آگاہی، علامات کی رہنمائی اور حفاظتی تعلیم",
            "privacy_pill": "🔒 نجی · محفوظ نہیں ہوتا",
            "erase_btn": "مٹائیں اور دوبارہ شروع کریں",
            "disclaimer_prefix": "صرف تعلیمی آگاہی:",
            "disclaimer_body": "ChatVivia تشخیص نہیں کرتا اور نہ ہی ڈاکٹر کا متبادل ہے۔ ہنگامی حالت میں فوراً طبی مدد لیں۔",
            "step_prefix": "آگاہی چیک · مرحلہ",
            "of": "از",
            "skip_free": "براہِ راست سوال پوچھیں",
            "placeholder": "اپنا جواب لکھیں یا کوئی سوال پوچھیں…",
            "send": "بھیجیں",
            "start_session": "سیشن شروع کریں",
            "guided_btn": "5 مرحلوں کا چیک",
            "free_btn": "کھل کر پوچھیں",
            "signal_title": "آگاہی کا اشارہ",
            "signal_pending": "زیرِ التوا",
            "signal_headline_default": "چیک مکمل کریں یا علامات بتائیں",
            "signal_summary_default": "یہاں غیر تشخیصی حفاظتی رہنمائی ظاہر ہوگی۔",
            "noted_factors": "درج عوامل",
            "screening_notes": "اسکریننگ کی ہدایات",
            "guides_title": "مستند عوامی صحت گائیڈز",
            "guides_caption": "WHO، NHS، CDC اور ACS کے مستند ذرائع",
            "thinking": "سوچ رہا ہے…",
        },
    },
    "id": {
        "disclaimer": (
            "Hanya untuk edukasi dan kesadaran kesehatan — ChatVivia tidak memberikan diagnosis medis dan tidak menggantikan dokter. "
            "Selalu konsultasikan gejala Anda dengan tenaga medis."
        ),
        "emergency": (
            "**Segera cari pertolongan medis darurat.**\n\n"
            "Gejala yang Anda sebutkan memerlukan evaluasi medis segera. Hubungi **112** / **119** atau segera kunjungi UGD terdekat."
        ),
        "greeting_guided": (
            "Halo dan selamat datang di **ChatVivia**, asisten kesadaran dini dan dukungan onkologi wanita Anda.\n\n"
            "Saya dapat memandu Anda melalui **pemeriksaan kesadaran privat 5 pertanyaan** (usia, riwayat keluarga, riwayat reproduksi, "
            "gaya hidup, dan gejala) lalu membagikan panduan skrining preventif dan sumber tepercaya.\n\n"
            "*Sesi Anda hanya tersimpan sementara di memori dan tidak pernah disimpan ke disk. Hanya edukasi kesehatan, bukan diagnosis.*"
        ),
        "greeting_free": (
            "Halo dan selamat datang di **ChatVivia**. Tanyakan apa saja tentang **kanker payudara, serviks, ovarium, atau rahim**, "
            "tanda peringatan dini, dan skrining pencegahan."
        ),
        "steps": {
            "age": (
                "Pertama, berapa **usia** (atau rentang usia) Anda?",
                [("Di bawah 25", "Usia saya 22 tahun"), ("25–39", "Usia saya 32 tahun"), ("40–49", "Usia saya 44 tahun"), ("50–64", "Usia saya 56 tahun"), ("65+", "Usia saya 68 tahun")],
            ),
            "family_history": (
                "Apakah ada **riwayat keluarga** kanker payudara, ovarium, rahim, atau serviks (atau BRCA / sindrom Lynch)?",
                [
                    ("Tidak ada riwayat keluarga", "Tidak ada riwayat keluarga kanker"),
                    ("Kanker payudara di keluarga", "Ibu atau saudara perempuan saya pernah kanker payudara"),
                    ("Kanker ovarium / rahim", "Ada riwayat keluarga kanker ovarium atau rahim"),
                    ("BRCA / sindrom Lynch", "Ada BRCA atau sindrom Lynch di keluarga"),
                    ("Tidak yakin", "Saya tidak yakin mengenai riwayat keluarga"),
                ],
            ),
            "reproductive_history": (
                "Apakah Anda dalam tahap **pra-menopause atau pasca-menopause**, dan apakah skrining Pap smear / HPV Anda rutin?",
                [
                    ("Pra-menopause, skrining rutin", "Pra-menopause dan skrining serviks rutin"),
                    ("Pra-menopause, skrining terlewat", "Pra-menopause dan skrining terlewat"),
                    ("Pasca-menopause", "Saya sudah pasca-menopause"),
                    ("Lewati", "Saya ingin melewati pertanyaan ini"),
                ],
            ),
            "lifestyle": (
                "Apakah ada **faktor gaya hidup** yang perlu diperhatikan (merokok, alkohol, aktivitas fisik)?",
                [
                    ("Tidak merokok, aktif", "Tidak merokok, olahraga teratur"),
                    ("Merokok", "Saya merokok saat ini"),
                    ("Konsumsi alkohol rutin", "Konsumsi alkohol rutin"),
                    ("Kurang aktivitas fisik", "Aktivitas fisik rendah"),
                    ("Lewati", "Tidak ada faktor khusus"),
                ],
            ),
            "symptoms": (
                "Terakhir, apakah Anda mengalami **gejala baru atau menetap** saat ini (benjolan payudara, perdarahan vagina tidak biasa, perut kembung terus-menerus, nyeri panggul, atau tidak ada)?",
                [
                    ("Tidak ada gejala saat ini", "Tidak ada gejala, hanya ingin belajar pencegahan"),
                    ("Benjolan payudara / perubahan puting", "Saya merasakan benjolan baru di payudara"),
                    ("Perdarahan vagina tidak biasa", "Saya mengalami perdarahan vagina tidak biasa"),
                    ("Kembung menetap / nyeri panggul", "Saya mengalami perut kembung menetap dan nyeri panggul"),
                    ("Keputihan tidak biasa", "Saya mengalami keputihan tidak biasa"),
                ],
            ),
        },
        "post_replies": [
            ("Pertanyaan untuk dokter", "Pertanyaan apa yang sebaiknya saya tanyakan ke dokter saat konsultasi?"),
            ("Tanda dini kanker payudara", "Jelaskan tanda awal kanker payudara dan mamografi"),
            ("Skrining serviks & HPV", "Jelaskan skrining Pap smear, tes HPV, dan vaksinasi HPV"),
            ("Tanda kanker ovarium & rahim", "Apa tanda peringatan kanker ovarium dan rahim?"),
        ],
        "risk": {
            "low": ("Kesadaran Preventif Rutin", "Tidak ada tanda peringatan mendesak yang teridentifikasi. Menjaga skrining rutin adalah langkah yang sangat baik."),
            "moderate": ("Disarankan Diskusi Medis", "Beberapa faktor atau gejala yang Anda sebutkan sebaiknya didiskusikan dengan dokter atau ginekolog."),
            "high": ("Disarankan Pemeriksaan Medis Segera", "Beberapa gejala yang Anda bagikan sebaiknya segera diperiksa oleh tenaga medis. Banyak penyebab yang jinak, dan pemeriksaan dini memberi ketenangan."),
        },
        "ui": {
            "subtitle": "Kesadaran Dini, Panduan Gejala & Edukasi Preventif Onkologi Wanita",
            "privacy_pill": "🔒 Privat · Tidak Disimpan",
            "erase_btn": "Hapus & Mulai Ulang",
            "disclaimer_prefix": "Hanya edukasi kesehatan:",
            "disclaimer_body": "ChatVivia tidak mendiagnosis penyakit dan tidak menggantikan dokter. Untuk gejala darurat, segera ke UGD.",
            "step_prefix": "Pemeriksaan Kesadaran · Langkah",
            "of": "dari",
            "skip_free": "Lanjut ke tanya jawab bebas",
            "placeholder": "Tulis jawaban atau ajukan pertanyaan…",
            "send": "Kirim",
            "start_session": "Mulai Sesi",
            "guided_btn": "Cek 5 Langkah",
            "free_btn": "Tanya Bebas",
            "signal_title": "Sinyal Kesadaran",
            "signal_pending": "Menunggu",
            "signal_headline_default": "Selesaikan cek atau bagikan gejala",
            "signal_summary_default": "Panduan preventif non-diagnostik Anda akan muncul di sini.",
            "noted_factors": "Faktor Tercatat",
            "screening_notes": "Catatan Skrining Preventif",
            "guides_title": "Panduan Kesehatan Publik Tepercaya",
            "guides_caption": "Dikurasi dari WHO, NHS, CDC, dan ACS",
            "thinking": "Sedang berpikir…",
        },
    },
    "ru": {
        "disclaimer": (
            "Только для образовательной осведомлённости — ChatVivia не ставит диагнозов и не заменяет врача. "
            "При любых симптомах обязательно обратитесь к специалисту."
        ),
        "emergency": (
            "**Пожалуйста, немедленно обратитесь за экстренной медицинской помощью.**\n\n"
            "Описанные симптомы требуют срочного осмотра врача. Позвоните **103** или **112** либо обратитесь в ближайшее отделение скорой помощи."
        ),
        "greeting_guided": (
            "Здравствуйте и добро пожаловать в **ChatVivia** — ваш помощник по ранней осведомлённости и профилактике женской онкологии.\n\n"
            "Я могу провести для вас короткую конфиденциальную **проверку из 5 вопросов** (возраст, семейный анамнез, "
            "репродуктивное здоровье, образ жизни и симптомы) и поделиться рекомендациями по скринингу и надёжными источниками.\n\n"
            "*Сессия хранится только во временной памяти и никогда не сохраняется на диск. Это просвещение, а не медицинский диагноз.*"
        ),
        "greeting_free": (
            "Здравствуйте и добро пожаловать в **ChatVivia**. Задайте любой вопрос о **раке молочной железы, шейки матки, "
            "яичников или эндометрия**, ранних признаках и профилактическом скрининге."
        ),
        "steps": {
            "age": (
                "Сначала подскажите ваш **возраст** (или возрастную группу)?",
                [("До 25", "Мне 22 года"), ("25–39", "Мне 32 года"), ("40–49", "Мне 44 года"), ("50–64", "Мне 56 лет"), ("65+", "Мне 68 лет")],
            ),
            "family_history": (
                "Есть ли в вашей **семье** случаи рака молочной железы, яичников, матки или шейки матки (или мутации BRCA / синдром Линча)?",
                [
                    ("Нет семейного анамнеза", "В семье нет известных случаев рака"),
                    ("Рак молочной железы в семье", "У мамы или сестры был рак молочной железы"),
                    ("Рак яичников / матки", "Семейный анамнез рака яичников или матки"),
                    ("BRCA / синдром Линча", "В семье есть BRCA или синдром Линча"),
                    ("Не уверена", "Я не уверена в семейном анамнезе"),
                ],
            ),
            "reproductive_history": (
                "Вы находитесь в **пре- или постменопаузе**, и проходите ли вы регулярно ПАП-тест / тест на ВПЧ?",
                [
                    ("Пременопауза, скрининг регулярно", "Пременопауза, скрининг прохожу регулярно"),
                    ("Пременопауза, скрининг пропущен", "Пременопауза, давно не проходила скрининг"),
                    ("Постменопауза", "У меня постменопауза"),
                    ("Пропустить", "Предпочитаю пропустить этот вопрос"),
                ],
            ),
            "lifestyle": (
                "Есть ли **факторы образа жизни**, которые стоит учесть (курение, алкоголь, физическая активность)?",
                [
                    ("Не курю, активна", "Не курю, регулярная физическая активность"),
                    ("Курю", "Я курю"),
                    ("Регулярный алкоголь", "Регулярно употребляю алкоголь"),
                    ("Низкая активность", "Малоподвижный образ жизни"),
                    ("Пропустить", "Особых факторов нет"),
                ],
            ),
            "symptoms": (
                "Наконец, есть ли у вас сейчас **новые или сохраняющиеся симптомы** (уплотнение в груди, необычные вагинальные кровотечения, постоянное вздутие живота, тазовая боль или нет)?",
                [
                    ("Симптомов нет", "Симптомов нет, интересуюсь профилактикой"),
                    ("Уплотнение в груди", "Я заметила новое уплотнение в груди"),
                    ("Необычное вагинальное кровотечение", "У меня необычное вагинальное кровотечение"),
                    ("Постоянное вздутие / боль в тазу", "Постоянное вздутие живота и боль в тазу"),
                    ("Необычные выделения", "У меня необычные выделения"),
                ],
            ),
        },
        "post_replies": [
            ("Вопросы врачу", "Какие вопросы задать врачу на приёме?"),
            ("Признаки рака груди", "Расскажи о ранних признаках рака молочной железы и маммографии"),
            ("Скрининг шейки матки и ВПЧ", "Объясни ПАП-тест, тест на ВПЧ и вакцинацию"),
            ("Признаки рака яичников и матки", "Каковы тревожные признаки рака яичников и матки?"),
        ],
        "risk": {
            "low": ("Плановая Профилактическая Осведомлённость", "Срочных тревожных признаков не выявлено. Регулярные профилактические осмотры — отличный шаг."),
            "moderate": ("Рекомендуется Обсудить с Врачом", "Некоторые указанные симптомы или факторы стоит обсудить с терапевтом или гинекологом."),
            "high": ("Рекомендуется Скорая Консультация Врача", "Некоторые упомянутые симптомы заслуживают скорой оценки специалиста. Многие причины доброкачественны, а ранний осмотр даёт спокойствие."),
        },
        "ui": {
            "subtitle": "Ранняя Осведомлённость, Ориентир по Симптомам и Профилактическое Просвещение",
            "privacy_pill": "🔒 Приватно · Не сохраняется",
            "erase_btn": "Очистить и начать заново",
            "disclaimer_prefix": "Только в образовательных целях:",
            "disclaimer_body": "ChatVivia не ставит диагнозов и не заменяет врача. При экстренных симптомах немедленно обратитесь за помощью.",
            "step_prefix": "Проверка · Шаг",
            "of": "из",
            "skip_free": "Перейти к свободным вопросам",
            "placeholder": "Введите ответ или задайте вопрос…",
            "send": "Отправить",
            "start_session": "Начать сессию",
            "guided_btn": "Проверка из 5 шагов",
            "free_btn": "Свободный вопрос",
            "signal_title": "Сигнал осведомлённости",
            "signal_pending": "Ожидание",
            "signal_headline_default": "Пройдите проверку или опишите симптомы",
            "signal_summary_default": "Здесь появятся недиагностические рекомендации по профилактике.",
            "noted_factors": "Отмеченные факторы",
            "screening_notes": "Рекомендации по скринингу",
            "guides_title": "Надёжные материалы по здоровью",
            "guides_caption": "Источники ВОЗ (WHO), NHS, CDC и ACS",
            "thinking": "Думаю…",
        },
    },
    "sw": {
        "disclaimer": (
            "Kwa elimu na ufahamu wa afya pekee — ChatVivia haitoi utambuzi wa kitabibu wala haichukui nafasi ya daktari. "
            "Tafadhali wasiliana na mtaalamu wa afya kwa dalili zozote."
        ),
        "emergency": (
            "**Tafadhali tafuta msaada wa dharura wa kitabibu mara moja.**\n\n"
            "Dalili unazoeleza (kama kutokwa na damu nyingi sana, maumivu makali ya ghafla, maumivu ya kifua, "
            "kupumua kwa shida au kuzimia) zinahitaji uchunguzi wa haraka. Piga namba ya dharura ya eneo lako (**112** / **999**) au nenda hospitali iliyo karibu mara moja."
        ),
        "greeting_guided": (
            "Habari na karibu **ChatVivia**, msaidizi wako wa ufahamu wa mapema na msaada kuhusu saratani za wanawake.\n\n"
            "Ninaweza kukuongoza kupitia **ukaguzi mfupi wa faragha wa maswali 5** (umri, historia ya familia, historia ya uzazi, "
            "mtindo wa maisha na dalili) kisha nikushirikishe mwongozo wa uchunguzi wa kinga na vyanzo vya kuaminika.\n\n"
            "*Mazungumzo yako hukaa kwenye kumbukumbu ya muda pekee na hayahifadhiwi kamwe. Hii ni elimu ya afya pekee, si utambuzi wa kitabibu.*"
        ),
        "greeting_free": (
            "Habari na karibu **ChatVivia**. Niulize chochote kuhusu **saratani ya matiti, shingo ya kizazi, ovari au mji wa mimba**, "
            "dalili za mapema na uchunguzi wa kinga."
        ),
        "steps": {
            "age": (
                "Kwanza, una **umri** gani (au kundi gani la umri)? Hii husaidia kuboresha mwongozo wa uchunguzi wa kinga.",
                [("Chini ya 25", "Nina umri wa miaka 22"), ("25–39", "Nina umri wa miaka 32"), ("40–49", "Nina umri wa miaka 44"), ("50–64", "Nina umri wa miaka 56"), ("65+", "Nina umri wa miaka 68")],
            ),
            "family_history": (
                "Asante. Je, kuna **historia ya familia** ya saratani ya matiti, ovari, mji wa mimba au shingo ya kizazi (au BRCA / ugonjwa wa Lynch)?",
                [
                    ("Hakuna historia ya familia", "Hakuna historia ya saratani katika familia"),
                    ("Saratani ya matiti katika familia", "Mama au dada yangu aliwahi kupata saratani ya matiti"),
                    ("Saratani ya ovari / mji wa mimba", "Historia ya familia ya saratani ya ovari au mji wa mimba"),
                    ("BRCA / ugonjwa wa Lynch", "Kuna BRCA au ugonjwa wa Lynch katika familia"),
                    ("Sina uhakika", "Sina uhakika kuhusu historia ya familia"),
                ],
            ),
            "reproductive_history": (
                "Kuhusu **historia yako ya hedhi na uzazi**, je, uko kabla au baada ya kukoma hedhi (menopause), na je, unafanya uchunguzi wa shingo ya kizazi (Pap/HPV) mara kwa mara?",
                [
                    ("Kabla ya kukoma hedhi, uchunguzi wa mara kwa mara", "Kabla ya kukoma hedhi na ninafanya uchunguzi wa shingo ya kizazi"),
                    ("Kabla ya kukoma hedhi, nimechelewa uchunguzi", "Kabla ya kukoma hedhi na nimechelewa uchunguzi"),
                    ("Baada ya kukoma hedhi", "Nimekomaa hedhi (baada ya kukoma hedhi)"),
                    ("Ruka swali", "Ningependa kuruka swali hili"),
                ],
            ),
            "lifestyle": (
                "Je, kuna **mambo ya mtindo wa maisha** ungependa tuzingatie (uvutaji sigara, pombe, mazoezi)?",
                [
                    ("Sivuti sigara, nafanya mazoezi", "Sivuti sigara, nafanya mazoezi mara kwa mara"),
                    ("Ninavuta sigara", "Ninavuta sigara kwa sasa"),
                    ("Matumizi ya pombe mara kwa mara", "Ninatumia pombe mara kwa mara"),
                    ("Mazoezi kidogo", "Sifanyi mazoezi ya kutosha"),
                    ("Ruka swali", "Hakuna jambo maalum la kuongeza"),
                ],
            ),
            "symptoms": (
                "Mwisho, je, una **dalili zozote mpya au zinazoendelea** kwa sasa (kama uvimbe kwenye titi, kutokwa na damu ukeni isiyo ya kawaida, tumbo kujaa gesi kwa muda mrefu, maumivu ya nyonga, au hakuna)?",
                [
                    ("Hakuna dalili kwa sasa", "Sina dalili kwa sasa, najifunza kuhusu kinga"),
                    ("Uvimbe kwenye titi / mabadiliko ya chuchu", "Nimehisi uvimbe mpya kwenye titi"),
                    ("Kutokwa na damu ukeni isiyo ya kawaida", "Ninatokwa na damu ukeni isiyo ya kawaida"),
                    ("Tumbo kujaa gesi muda mrefu / maumivu ya nyonga", "Tumbo linajaa gesi muda mrefu na nina maumivu ya nyonga"),
                    ("Uchafu ukeni usio wa kawaida", "Nina uchafu ukeni usio wa kawaida"),
                ],
            ),
        },
        "post_replies": [
            ("Maswali ya kumuuliza daktari", "Ni maswali gani nimuulize daktari wangu ninapoenda kliniki?"),
            ("Dalili za mapema za saratani ya matiti", "Nieleze dalili za mapema za saratani ya matiti na mamogramu"),
            ("Uchunguzi wa shingo ya kizazi na HPV", "Eleza uchunguzi wa shingo ya kizazi na chanjo ya HPV"),
            ("Dalili za ovari na mji wa mimba", "Ni zipi dalili za tahadhari za saratani ya ovari na mji wa mimba?"),
        ],
        "risk": {
            "low": ("Ufahamu wa Kawaida wa Kinga", "Kulingana na uliyoshiriki, hakuna dalili za tahadhari ya haraka zilizoonekana. Kuendelea na uchunguzi wa mara kwa mara ni hatua nzuri sana."),
            "moderate": ("Ushauri wa Kumuona Daktari", "Umeshiriki baadhi ya dalili au mambo yanayostahili kuzungumza na daktari au daktari wa magonjwa ya wanawake."),
            "high": ("Uchunguzi wa Haraka wa Daktari Unapendekezwa", "Baadhi ya dalili ulizotaja zinastahili kutathminiwa mapema na mtaalamu wa afya. Sababu nyingi si za saratani, na kupima mapema huleta amani ya moyo."),
        },
        "ui": {
            "subtitle": "Ufahamu wa Mapema, Mwongozo wa Dalili na Elimu ya Kinga kwa Wanawake",
            "privacy_pill": "🔒 Faragha · Haihifadhiwi",
            "erase_btn": "Futa na Anza Upya",
            "disclaimer_prefix": "Elimu ya afya pekee:",
            "disclaimer_body": "ChatVivia haitoi utambuzi wa ugonjwa wala haichukui nafasi ya daktari. Kwa dalili za dharura, tafuta huduma ya hospitali mara moja.",
            "step_prefix": "Ukaguzi wa Ufahamu · Hatua",
            "of": "kati ya",
            "skip_free": "Nenda kwa maswali huru",
            "placeholder": "Andika jibu lako au uliza swali…",
            "send": "Tuma",
            "start_session": "Anza Mazungumzo",
            "guided_btn": "Ukaguzi wa Hatua 5",
            "free_btn": "Uliza Huru",
            "signal_title": "Ishara ya Ufahamu",
            "signal_pending": "Inasubiri",
            "signal_headline_default": "Kamilisha ukaguzi au eleza dalili",
            "signal_summary_default": "Mwongozo wako binafsi wa kinga (usio wa utambuzi) utaonekana hapa.",
            "noted_factors": "Mambo Yaliyorekodiwa",
            "screening_notes": "Mwongozo wa Uchunguzi",
            "guides_title": "Miongozo ya Afya Inayoaminika",
            "guides_caption": "Vyanzo kutoka WHO, NHS, CDC na ACS",
            "thinking": "Inafikiria…",
        },
    },
}


def get_translation(code: str) -> Dict:
    return TRANSLATIONS[normalize_language(code)]
