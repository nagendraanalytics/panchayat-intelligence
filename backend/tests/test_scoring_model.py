from app.rules.engine import (
    anchor_interpolate,
    evaluate_subject,
    evaluate_gp,
    quadrant,
)
from app.rules.ast_library import SUBJECT_REGISTRY


def test_anchor_interpolation_basic():
    anchors = [(25, 0), (50, 40), (70, 60), (90, 80), (95, 100)]
    assert anchor_interpolate(25, anchors) == 0
    assert anchor_interpolate(50, anchors) == 40
    assert anchor_interpolate(60, anchors) == 50
    assert anchor_interpolate(95, anchors) == 100
    assert anchor_interpolate(100, anchors) == 100


def test_subject_11_rampur_high():
    raw = {
        "S11-I02": 96, "S11-I04": 97, "S11-I07": 8, "S11-I09": 100,
        "S11-I13": 97, "S11-I18": 75, "S11-I24": 80, "S11-I28": 8, "S11-I29": 6,
    }
    res = evaluate_subject(11, raw)
    assert res["not_assessed"] is False
    assert 94 <= res["score"] <= 100


def test_subject_17_rampur_education_blocker():
    raw = {
        "S17-I01": 70, "S17-I05": 82, "S17-I10": 80, "S17-I17": 78,
        "S17-I21": 55, "S17-I27": 6, "S17-I31": 90, "S17-I36": 55, "S17-I37": 1,
    }
    res = evaluate_subject(17, raw)
    assert res["not_assessed"] is False
    assert 45 <= res["score"] < 60


def test_floor_rule_blocks_excellent():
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
        subject_improvements={1: 95, 11: 95, 17: 80},
    )
    assert result["tier1_min"] is not None
    assert result["tier1_min"] < 60
    assert result["class_band"] != "Excellent"
    assert result["floor_rule_ok"] is False
    assert "floor" in result["floor_reason"].lower()


def test_quadrant():
    assert quadrant(70, 60) == "Leader"
    assert quadrant(50, 60) == "Rising"
    assert quadrant(70, 30) == "Stagnant"
    assert quadrant(40, 20) == "Lagging"


def test_tier1_registry_complete():
    tier1 = {10, 11, 13, 14, 17, 23, 28}
    assert tier1.issubset(SUBJECT_REGISTRY.keys())


def test_subject_10_housing_high():
    raw = {"S10-I01": 98, "S10-I02": 92, "S10-I03": 99, "S10-I04": 90, "S10-I05": 6, "S10-I06": 6}
    res = evaluate_subject(10, raw)
    assert res["not_assessed"] is False and res["tier"] == 1 and res["score"] >= 90


def test_subject_13_roads_high():
    raw = {"S13-I01": 97, "S13-I02": 90, "S13-I03": 95, "S13-I04": 100, "S13-I05": 80, "S13-I06": 6, "S13-I07": 5}
    res = evaluate_subject(13, raw)
    assert res["not_assessed"] is False and res["tier"] == 1 and res["score"] >= 90


def test_subject_14_electrification_high():
    raw = {"S14-I01": 99, "S14-I02": 96, "S14-I03": 18, "S14-I05": 95, "S14-I06": 8, "S14-I07": 40}
    res = evaluate_subject(14, raw)
    assert res["not_assessed"] is False and res["tier"] == 1 and res["score"] >= 90


def test_subject_23_health_mid():
    raw = {"S23-I01": 90, "S23-I02": 75, "S23-I03": 91, "S23-I05": 75, "S23-I06": 10, "S23-I07": 15, "S23-I08": 4}
    res = evaluate_subject(23, raw)
    assert res["not_assessed"] is False and res["tier"] == 1 and 75 <= res["score"] <= 95


def test_subject_28_pds_high():
    raw = {"S28-I01": 98, "S28-I02": 99, "S28-I03": 93, "S28-I04": 4, "S28-I05": 7, "S28-I06": 4}
    res = evaluate_subject(28, raw)
    assert res["not_assessed"] is False and res["tier"] == 1 and res["score"] >= 90


def test_all_tier1_evaluated_together():
    raw = {
        10: {"S10-I01": 98, "S10-I02": 92, "S10-I03": 99, "S10-I04": 90, "S10-I05": 6, "S10-I06": 6},
        11: {"S11-I02": 96, "S11-I04": 97, "S11-I07": 8, "S11-I09": 100, "S11-I13": 97, "S11-I18": 75, "S11-I24": 80, "S11-I28": 8, "S11-I29": 6},
        13: {"S13-I01": 97, "S13-I02": 90, "S13-I03": 95, "S13-I04": 100, "S13-I05": 80, "S13-I06": 6, "S13-I07": 5},
        14: {"S14-I01": 99, "S14-I02": 96, "S14-I03": 18, "S14-I05": 95, "S14-I06": 8, "S14-I07": 40},
        17: {"S17-I01": 70, "S17-I05": 82, "S17-I10": 80, "S17-I17": 78, "S17-I21": 55, "S17-I27": 6, "S17-I31": 90, "S17-I36": 55, "S17-I37": 1},
        23: {"S23-I01": 90, "S23-I02": 75, "S23-I03": 91, "S23-I05": 75, "S23-I06": 10, "S23-I07": 15, "S23-I08": 4},
        28: {"S28-I01": 98, "S28-I02": 99, "S28-I03": 93, "S28-I04": 4, "S28-I05": 7, "S28-I06": 4},
    }
    imps = {10: 80, 11: 92, 13: 85, 14: 88, 17: 4, 23: 70, 28: 90}
    result = evaluate_gp(subject_raw_values=raw, subject_improvements=imps)
    assert result["tier_status_means"][1] is not None
    assert result["tier1_min"] is not None and result["tier1_min"] < 60
    assert len([s for s in result["subjects"] if s["tier"] == 1]) == 7
    assert result["class_band"] in ("Good", "Moderate")
