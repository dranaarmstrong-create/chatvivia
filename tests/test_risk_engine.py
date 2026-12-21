"""Unit tests for the deterministic Symptom Awareness & Risk Rules Engine."""

from app.models import CancerTopic, IntakeProfile, RiskTier
from app.risk_engine import evaluate_risk, extract_profile_signals, parse_age_from_text


def test_low_risk_routine_awareness():
    profile = IntakeProfile(age=32, symptoms_raw="No current symptoms")
    result = evaluate_risk(profile)
    assert result.tier == RiskTier.LOW
    assert result.recommend_doctor_visit is False
    assert any("cervical" in rec.lower() for rec in result.screening_recommendations)


def test_moderate_risk_family_history_and_moderate_symptom():
    profile = IntakeProfile(age=44)
    extract_profile_signals("My mother had breast cancer and I have mild pelvic pain", profile)
    result = evaluate_risk(profile)
    assert result.tier in (RiskTier.MODERATE, RiskTier.HIGH)
    assert result.recommend_doctor_visit is True
    assert CancerTopic.BREAST in result.relevant_topics
    assert any("mammogram" in rec.lower() for rec in result.screening_recommendations)


def test_high_risk_breast_lump():
    profile = IntakeProfile(age=46, symptoms_raw="I noticed a new breast lump in my left breast")
    result = evaluate_risk(profile)
    assert result.tier == RiskTier.HIGH
    assert result.urgent_evaluation_advised is True
    assert CancerTopic.BREAST in result.relevant_topics


def test_high_risk_postmenopausal_bleeding():
    profile = IntakeProfile(
        age=58,
        is_postmenopausal=True,
        symptoms_raw="I had light vaginal spotting yesterday",
    )
    result = evaluate_risk(profile)
    assert result.tier == RiskTier.HIGH
    assert CancerTopic.UTERINE in result.relevant_topics
    assert any("after menopause" in ind.lower() for ind in result.triggered_indicators)


def test_negated_symptoms_do_not_trigger_high_risk():
    profile = IntakeProfile(age=35)
    extract_profile_signals("I have no breast lump and no bleeding", profile)
    result = evaluate_risk(profile, latest_text="No breast lump and no bleeding")
    assert result.tier == RiskTier.LOW
    assert len(result.triggered_indicators) == 0


def test_parse_age():
    assert parse_age_from_text("I am 44 years old") == 44
    assert parse_age_from_text("5") is None
    assert parse_age_from_text("prefer not to say") is None
