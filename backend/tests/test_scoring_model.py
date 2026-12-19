"""
Reproduces the Rampur GP worked example (Option A / PR 1).

Expected:
- Subject 11 Drinking Water = 99
- Subject 17 Education = 55
- Tier-1 floor rule blocks "Excellent" because Education = 55 < 60
"""
from app.rules.engine import (
    anchor_interpolate,
    evaluate_subject,
    evaluate_gp,
    quadrant,
)


def test_anchor_interpolation_basic():
    anchors = [(25, 0), (50, 40), (70, 60), (90, 80), (95, 100)]
    assert anchor_interpolate(25, anchors) == 0
    assert anchor_interpolate(50, anchors) == 40
    assert anchor_interpolate(60, anchors) == 50
    assert anchor_interpolate(95, anchors) == 100
    assert anchor_interpolate(100, anchors) == 100


def test_subject_11_rampur_high():
    # Rampur water: FHTC 97%, supply 8 h/day, samples 100%, schemes 97%, tariff 75%,
    # recharge 80%, problems 8%, new interventions 6
    raw = {
        "S11-I02": 96,     # % sources Class A/B -> ~100
        "S11-I04": 97,     # FHTC 97 -> 97.6
        "S11-I07": 8,      # supply 8 hrs -> 100
        "S11-I09": 100,    # samples 100% -> 100
        "S11-I13": 97,     # schemes 97 -> 100
        "S11-I18": 75,     # tariff 75 -> 80
        "S11-I24": 80,     # recharge 80 -> 80
        "S11-I28": 8,      # problems 8% (inverse) -> 100
        "S11-I29": 6,      # 6 interventions -> 100
    }
    res = evaluate_subject(11, raw)
    assert res["not_assessed"] is False
    # Expect very high score near 99
    assert 94 <= res["score"] <= 100


def test_subject_17_rampur_education_blocker():
    # Rampur education: retention 82%, SMC 6/12, attendance 78%,
    # enrolment 70%, infra 80%, FLN 55%, MDM 90%, problems 55%, interventions 1
    raw = {
        "S17-I01": 70,     # enrolment -> 60
        "S17-I05": 82,     # retention 82 -> 64
        "S17-I10": 80,     # infra 80% -> 80
        "S17-I17": 78,     # teacher attendance 78 -> ~56
        "S17-I21": 55,     # FLN 55% -> ~53.3
        "S17-I27": 6,      # SMC 6/12 -> ~53.3
        "S17-I31": 90,     # MDM 90% -> ~73.3
        "S17-I36": 55,     # problems 55% (inverse) -> ~20
        "S17-I37": 1,      # 1 intervention -> 40
    }
    res = evaluate_subject(17, raw)
    assert res["not_assessed"] is False
    # Score should be in the mid-50s, definitely below the 60 floor
    assert 45 <= res["score"] < 60


def test_floor_rule_blocks_excellent():
    # Build raw values: 11 very high, 17 mid-50s, 1 high (Tier 2)
    raw_11 = {
        "S11-I02": 96, "S11-I04": 97, "S11-I07": 8, "S11-I09": 100,
        "S11-I13": 97, "S11-I18": 75, "S11-I24": 80, "S11-I28": 8, "S11-I29": 6,
    }
    raw_17 = {
        "S17-I01": 70, "S17-I05": 82, "S17-I10": 80, "S17-I17": 78,
        "S17-I21": 55, "S17-I27": 6, "S17-I31": 90, "S17-I36": 55, "S17-I37": 1,
    }
    raw_1 = {
        "S01-I01": 85, "S01-I02": 170, "S01-I03": 10, "S01-I04": 85, "S01-I05": 85,
        "S01-I07": 45, "S01-I10": 80, "S01-I11": 10, "S01-I17": 80, "S01-I18": 80,
        "S01-I22": 80, "S01-I24": 55, "S01-I27": 20, "S01-I28": 5,
    }
    result = evaluate_gp(
        subject_raw_values={1: raw_1, 11: raw_11, 17: raw_17},
        subject_improvements={1: 80, 11: 92, 17: 4},
    )
    # Education (17) below 60 -> floor rule blocks Excellent
    assert result["tier1_min"] is not None
    assert result["tier1_min"] < 60
    assert result["class_band"] in ("Good", "Moderate")
    assert result["floor_rule_ok"] is False
    assert "floor rule" in result["floor_reason"].lower()


def test_quadrant():
    assert quadrant(70, 60) == "Leader"
    assert quadrant(50, 60) == "Rising"
    assert quadrant(70, 30) == "Stagnant"
    assert quadrant(40, 20) == "Lagging"