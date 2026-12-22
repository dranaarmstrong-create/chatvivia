"""Integration tests for FastAPI endpoints, guided intake flow, and privacy erasure."""

from fastapi.testclient import TestClient

from app.main import create_app


def test_health_endpoint():
    client = TestClient(create_app())
    res = client.get("/api/health")
    assert res.status_code == 200
    body = res.json()
    assert body["status"] == "ok"
    assert body["storage"] == "in-memory-only"


def test_full_guided_intake_flow_and_privacy_delete():
    client = TestClient(create_app())

    # 1. Start guided session
    start = client.post("/api/sessions", json={"guided_mode": True})
    assert start.status_code == 200
    data = start.json()
    sid = data["session_id"]
    assert data["intake_step"] == "age"
    assert len(data["quick_replies"]) > 0

    # 2. Age -> Family History -> Reproductive -> Lifestyle -> Symptoms
    steps = [
        ("I am 54", "family_history"),
        ("My sister had breast cancer", "reproductive_history"),
        ("I am post-menopausal", "lifestyle"),
        ("Non-smoker, regular exercise", "symptoms"),
        ("I noticed a new breast lump", "completed"),
    ]
    last_body = None
    for msg, expected_step in steps:
        res = client.post("/api/chat", json={"session_id": sid, "message": msg})
        assert res.status_code == 200
        last_body = res.json()
        assert last_body["intake_step"] == expected_step

    assert last_body is not None
    assert last_body["risk_assessment"]["tier"] == "high"
    assert last_body["risk_assessment"]["recommend_doctor_visit"] is True
    assert len(last_body["recommended_articles"]) >= 2

    # 3. Follow-up question after intake
    followup = client.post(
        "/api/chat",
        json={"session_id": sid, "message": "What questions should I ask my doctor?"},
    )
    assert followup.status_code == 200
    assert len(followup.json()["reply"]) > 20

    # 4. Privacy erase
    erase = client.delete(f"/api/sessions/{sid}")
    assert erase.status_code == 200
    assert erase.json()["deleted"] is True

    # 5. Subsequent chat with erased session returns 404
    after_erase = client.post("/api/chat", json={"session_id": sid, "message": "Hello?"})
    assert after_erase.status_code == 404


def test_emergency_escalation_interrupts_flow():
    client = TestClient(create_app())
    sid = client.post("/api/sessions", json={"guided_mode": False}).json()["session_id"]

    res = client.post(
        "/api/chat",
        json={"session_id": sid, "message": "I am soaking through a pad every hour and fainting"},
    )
    assert res.status_code == 200
    assert "immediate medical attention" in res.json()["reply"].lower()


def test_articles_endpoint():
    client = TestClient(create_app())
    res = client.get("/api/knowledge/articles", params={"topic": "ovarian"})
    assert res.status_code == 200
    articles = res.json()
    assert len(articles) >= 1
    assert any("ovarian" in a["title"].lower() for a in articles)


def test_languages_endpoint_and_rtl():
    client = TestClient(create_app())
    res = client.get("/api/languages")
    assert res.status_code == 200
    body = res.json()
    codes = {lang["code"] for lang in body["languages"]}
    assert {"en", "es", "fr", "pt", "it", "de", "sr", "ar", "ja", "hi", "el", "tr", "ur", "id", "ru", "sw"}.issubset(codes)

    # Arabic & Urdu sessions should return rtl=True
    ar = client.post("/api/sessions", json={"guided_mode": True, "language": "ar"}).json()
    assert ar["language"] == "ar"
    assert ar["rtl"] is True
    assert "ChatVivia" in ar["reply"]

    ur = client.post("/api/sessions", json={"guided_mode": True, "language": "ur"}).json()
    assert ur["language"] == "ur"
    assert ur["rtl"] is True

    # Greek session should return localized Greek greeting and detect Greek breast lump
    el = client.post("/api/sessions", json={"guided_mode": False, "language": "el"}).json()
    assert el["language"] == "el"
    assert el["rtl"] is False
    assert "Καλώς ήρθατε" in el["reply"] or "καλώς ήρθατε" in el["reply"]
    el_chat = client.post(
        "/api/chat",
        json={"session_id": el["session_id"], "message": "Παρατήρησα ένα νέο ογκίδιο στον μαστό", "language": "el"},
    ).json()
    assert el_chat["risk_assessment"]["tier"] == "high"


def test_multilingual_spanish_guided_flow_detects_high_risk():
    client = TestClient(create_app())
    start = client.post("/api/sessions", json={"guided_mode": True, "language": "es"}).json()
    sid = start["session_id"]
    assert start["language"] == "es"
    assert "bienvenida" in start["reply"].lower()

    steps = [
        "Tengo 48 años",
        "Mi madre tuvo cáncer de mama",
        "Estoy en post-menopausia",
        "No fumo, hago ejercicio regularmente",
        "Noté un bulto nuevo en el seno",
    ]
    last = None
    for msg in steps:
        res = client.post("/api/chat", json={"session_id": sid, "message": msg, "language": "es"})
        assert res.status_code == 200
        last = res.json()

    assert last is not None
    assert last["intake_step"] == "completed"
    assert last["risk_assessment"]["tier"] == "high"
    assert "Consulta Médica Pronta" in last["risk_assessment"]["headline"]


def test_doctor_visit_prep_endpoint_and_translation():
    client = TestClient(create_app())
    start = client.post("/api/sessions", json={"guided_mode": False, "language": "sw"}).json()
    sid = start["session_id"]

    client.post(
        "/api/chat",
        json={"session_id": sid, "message": "Nimehisi uvimbe mpya kwenye titi", "language": "sw"},
    )

    # Generate Doctor Visit Prep sheet translated into English for the doctor
    prep = client.post(f"/api/sessions/{sid}/visit-prep", json={"target_language": "en"})
    assert prep.status_code == 200
    body = prep.json()
    assert body["language"] == "en"
    assert body["risk_tier"] == "high"
    assert len(body["questions_for_doctor"]) >= 3
    assert len(body["screening_notes"]) >= 1

    # Unknown session returns 404
    missing = client.post("/api/sessions/nonexistent/visit-prep", json={})
    assert missing.status_code == 404


def test_screening_calendar_ics_export():
    client = TestClient(create_app())
    sid = client.post("/api/sessions", json={"guided_mode": True, "language": "en"}).json()["session_id"]
    client.post("/api/chat", json={"session_id": sid, "message": "I am 44"})

    res = client.get(f"/api/sessions/{sid}/screening-calendar.ics")
    assert res.status_code == 200
    assert "text/calendar" in res.headers["content-type"]
    assert "BEGIN:VCALENDAR" in res.text
    assert "BEGIN:VEVENT" in res.text
    assert "Mammogram" in res.text
    assert "END:VCALENDAR" in res.text

    missing = client.get("/api/sessions/nonexistent/screening-calendar.ics")
    assert missing.status_code == 404


def test_analyze_report_endpoint_validation_and_demo_explanation():
    client = TestClient(create_app())
    sid = client.post("/api/sessions", json={"guided_mode": False, "language": "en"}).json()["session_id"]

    # Valid PDF upload
    res = client.post(
        f"/api/sessions/{sid}/analyze-report",
        data={"report_type": "blood_test", "notes": "Explain CA-125"},
        files={"file": ("labs.pdf", b"%PDF-1.4 fake pdf bytes", "application/pdf")},
    )
    assert res.status_code == 200
    body = res.json()
    assert body["report_type"] == "blood_test"
    assert body["filename"] == "labs.pdf"
    assert "temporary memory" in body["explanation"].lower() or "doctor" in body["explanation"].lower()

    # Unsupported MIME type rejected with 400
    bad = client.post(
        f"/api/sessions/{sid}/analyze-report",
        data={"report_type": "other"},
        files={"file": ("script.txt", b"hello", "text/plain")},
    )
    assert bad.status_code == 400

    # Unknown session rejected with 404
    missing = client.post(
        "/api/sessions/nonexistent/analyze-report",
        data={"report_type": "blood_test"},
        files={"file": ("labs.pdf", b"%PDF-1.4", "application/pdf")},
    )
    assert missing.status_code == 404


def test_clinic_floating_widget_script_served():
    client = TestClient(create_app())
    res = client.get("/static/widget.js")
    assert res.status_code == 200
    assert "cv-launcher" in res.text
    assert "data-clinic" in res.text


def test_hospitals_directory_endpoint():
    client = TestClient(create_app())

    all_res = client.get("/api/hospitals")
    assert all_res.status_code == 200
    assert len(all_res.json()) == 19

    for region in ("uk", "europe", "usa"):
        r = client.get("/api/hospitals", params={"region": region})
        assert r.status_code == 200
        items = r.json()
        assert len(items) >= 4
        assert all(h["region"] == region for h in items)

    search = client.get("/api/hospitals", params={"q": "marsden"}).json()
    assert len(search) == 1
    assert "Royal Marsden" in search[0]["name"]

    serbia = client.get("/api/hospitals", params={"q": "serbia"}).json()
    assert len(serbia) == 4
    gak = client.get("/api/hospitals", params={"q": "gak"}).json()
    assert len(gak) == 2


def test_tts_endpoint_demo_fallback_and_validation():
    client = TestClient(create_app())
    # In local test environment without GEMINI_API_KEY, returns 503 so client uses browser fallback
    res = client.post("/api/tts", json={"text": "Hello from ChatVivia", "language": "en"})
    assert res.status_code == 503

    # Empty text rejected with 422
    bad = client.post("/api/tts", json={"text": "", "language": "en"})
    assert bad.status_code == 422







