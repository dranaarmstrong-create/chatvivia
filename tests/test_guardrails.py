"""Tests verifying non-diagnostic medical guardrails and emergency escalation."""

from app.guardrails import (
    build_emergency_response,
    detect_emergency,
    enforce_non_diagnostic_guardrails,
)


def test_emergency_detection():
    assert detect_emergency("I am soaking through a pad every hour and feeling fainting") is True
    assert detect_emergency("I have severe sudden pelvic pain and can't breathe") is True
    assert detect_emergency("When should I start getting mammograms?") is False


def test_emergency_response_directs_to_urgent_care():
    resp = build_emergency_response()
    assert "immediate medical attention" in resp.lower()
    assert "911" in resp


def test_guardrail_blocks_diagnostic_claims():
    unsafe = "Based on your lump, you definitely have breast cancer."
    sanitized, modified = enforce_non_diagnostic_guardrails(unsafe)
    assert modified is True
    assert "you definitely have breast cancer" not in sanitized.lower()
    assert "healthcare professional" in sanitized.lower()


def test_guardrail_blocks_definitive_rule_out():
    unsafe = "Don't worry, you definitely do not have cancer."
    sanitized, modified = enforce_non_diagnostic_guardrails(unsafe)
    assert modified is True
    assert "you definitely do not have cancer" not in sanitized.lower()


def test_guardrail_preserves_safe_awareness_language():
    safe = "Persistent bloating lasting more than two weeks is worth discussing with your doctor."
    sanitized, modified = enforce_non_diagnostic_guardrails(safe)
    assert modified is False
    assert sanitized == safe
