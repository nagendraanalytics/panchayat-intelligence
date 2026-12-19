"""
Pure-Python deterministic scoring engine (PR 1).

No external rule-engine dependency.
Computes:
- anchor interpolation (with direction inversion)
- sub-component weighted score (NR-aware)
- subject score
- tier means, composite, floor rule, quadrant
- structured rule_trace for every step
"""

from __future__ import annotations
from typing import Any
from dataclasses import dataclass, field, asdict

from app.rules.ast_library import (
    SUBJECT_REGISTRY,
    TIER_WEIGHTS,
    FLOOR_RULES,
    CLASS_BANDS,
    QUADRANT_IMPROVEMENT_CUTOFF,
    QUADRANT_STATUS_CUTOFF,
    SubjectSpec,
    SubComponentSpec,
    IndicatorSpec,
)


# ---------------------------------------------------------------------------
# Anchor interpolation
# ---------------------------------------------------------------------------
def anchor_interpolate(value: float, anchors: list[tuple[float, float]]) -> float:
    """Linearly interpolate value between anchor points (ascending x)."""
    if not anchors:
        return 0.0
    if value <= anchors[0][0]:
        return float(anchors[0][1])
    for i in range(1, len(anchors)):
        x0, y0 = anchors[i - 1]
        x1, y1 = anchors[i]
        if value <= x1:
            if x1 == x0:
                return float(y1)
            return float(y0 + (y1 - y0) * (value - x0) / (x1 - x0))
    return float(anchors[-1][1])


def score_indicator(spec: IndicatorSpec, raw_value: float | None) -> dict[str, Any]:
    """Normalise a single indicator to 0-100 respecting direction."""
    if raw_value is None:
        return {
            "indicator_id": spec["id"],
            "raw_value": None,
            "nr_flag": True,
            "normalised": None,
            "note": "NR — excluded from sub-component mean",
        }
    anchors = spec["anchors"]
    # Anchors are written with y ascending as the *goodness* scale.
    # For direction "-", the anchor pairs already invert the score (e.g. low=% -> high score).
    score = anchor_interpolate(float(raw_value), anchors)
    return {
        "indicator_id": spec["id"],
        "raw_value": float(raw_value),
        "nr_flag": False,
        "normalised": round(score, 2),
        "direction": spec["direction"],
    }


# ---------------------------------------------------------------------------
# Sub-component / Subject / GP evaluation
# ---------------------------------------------------------------------------
def evaluate_sub_component(
    spec: SubComponentSpec,
    raw_values: dict[str, float | None],
) -> dict[str, Any]:
    indicator_results = []
    scored_values = []
    for ind in spec["indicators"]:
        res = score_indicator(ind, raw_values.get(ind["id"]))
        indicator_results.append(res)
        if not res["nr_flag"] and res["normalised"] is not None:
            scored_values.append(res["normalised"])

    if not scored_values:
        return {
            "sub_component_id": spec["id"],
            "name": spec["name"],
            "weight": spec["weight"],
            "score": None,
            "not_assessed": True,
            "indicators": indicator_results,
        }

    score = sum(scored_values) / len(scored_values)
    return {
        "sub_component_id": spec["id"],
        "name": spec["name"],
        "weight": spec["weight"],
        "score": round(score, 2),
        "not_assessed": False,
        "indicators": indicator_results,
    }


def evaluate_subject(
    subject_no: int,
    raw_values: dict[str, float | None],
) -> dict[str, Any]:
    """Evaluate one subject. NR sub-components are excluded and remaining weights re-normalised."""
    spec: SubjectSpec = SUBJECT_REGISTRY[subject_no]
    sub_results = []
    for sc in spec["sub_components"]:
        sub_results.append(evaluate_sub_component(sc, raw_values))

    assessed = [r for r in sub_results if not r["not_assessed"] and r["score"] is not None]
    if not assessed:
        return {
            "subject_no": subject_no,
            "name": spec["name"],
            "tier": spec["tier"],
            "weight_points": spec["weight_points"],
            "score": None,
            "not_assessed": True,
            "sub_components": sub_results,
        }

    # Re-normalise weights across assessed sub-components
    total_w = sum(r["weight"] for r in assessed)
    weighted = sum((r["score"] * r["weight"]) for r in assessed) / total_w if total_w > 0 else 0.0

    return {
        "subject_no": subject_no,
        "name": spec["name"],
        "tier": spec["tier"],
        "weight_points": spec["weight_points"],
        "score": round(weighted, 2),
        "not_assessed": False,
        "sub_components": sub_results,
    }


def classify(composite: float, tier1_min: float | None) -> tuple[str, bool, str]:
    """
    Apply composite bands + Tier-1 floor rules.
    Returns (class_band, floor_rule_ok, reason).
    """
    if composite >= CLASS_BANDS["excellent"]:
        if tier1_min is None or tier1_min >= FLOOR_RULES["excellent_min_tier1"]:
            return "Excellent", True, "Composite >= 80 and Tier-1 floor met"
        return "Good", False, (
            f"Composite {composite} >= 80 but Tier-1 min {tier1_min} < "
            f"{FLOOR_RULES['excellent_min_tier1']} (floor rule downgrade)"
        )

    if composite >= CLASS_BANDS["good"]:
        if tier1_min is None or tier1_min >= FLOOR_RULES["good_min_tier1"]:
            return "Good", True, "Composite 60–79.9 and Tier-1 floor met"
        return "Moderate", False, (
            f"Composite {composite} >= 60 but Tier-1 min {tier1_min} < "
            f"{FLOOR_RULES['good_min_tier1']} (floor rule downgrade)"
        )

    if composite >= CLASS_BANDS["moderate"]:
        return "Moderate", True, "Composite 40–59.9"

    return "Poor", True, "Composite < 40"


def quadrant(status: float, improvement: float) -> str:
    good_status = status >= QUADRANT_STATUS_CUTOFF
    improving = improvement >= QUADRANT_IMPROVEMENT_CUTOFF
    if good_status and improving:
        return "Leader"
    if not good_status and improving:
        return "Rising"
    if good_status and not improving:
        return "Stagnant"
    return "Lagging"


def evaluate_gp(
    subject_raw_values: dict[int, dict[str, float | None]],
    subject_improvements: dict[int, float] | None = None,
) -> dict[str, Any]:
    """
    Evaluate a GP across all subjects present in subject_raw_values.
    - subject_raw_values: {subject_no: {indicator_id: raw_value}}
    - subject_improvements: optional {subject_no: improvement_score (0-100)}
      If absent, improvement defaults to 0 for aggregation purposes.
    """
    subject_results = []
    for subject_no, raw in subject_raw_values.items():
        if subject_no not in SUBJECT_REGISTRY:
            continue
        res = evaluate_subject(subject_no, raw)
        res["improvement"] = (
            subject_improvements.get(subject_no, 0.0)
            if subject_improvements else 0.0
        )
        subject_results.append(res)

    # Tier means (excluding not-assessed)
    tier_values: dict[int, list[float]] = {1: [], 2: [], 3: []}
    tier_improvements: dict[int, list[float]] = {1: [], 2: [], 3: []}
    tier1_statuses: list[float] = []

    for r in subject_results:
        if r["not_assessed"] or r["score"] is None:
            continue
        tier_values[r["tier"]].append(r["score"])
        tier_improvements[r["tier"]].append(r.get("improvement", 0.0))
        if r["tier"] == 1:
            tier1_statuses.append(r["score"])

    tier_status_means = {
        t: (sum(v) / len(v) if v else None) for t, v in tier_values.items()
    }
    tier_improvement_means = {
        t: (sum(v) / len(v) if v else 0.0) for t, v in tier_improvements.items()
    }

    # Composite — re-normalise tier weights across tiers that have data
    active_tiers = {t: w for t, w in TIER_WEIGHTS.items() if tier_status_means[t] is not None}
    total_tw = sum(active_tiers.values())
    if total_tw > 0:
        status_composite = sum(
            tier_status_means[t] * w for t, w in active_tiers.items()
        ) / total_tw
        improvement_composite = sum(
            tier_improvement_means[t] * w for t, w in active_tiers.items()
        ) / total_tw
    else:
        status_composite = 0.0
        improvement_composite = 0.0

    performance_composite = 0.70 * status_composite + 0.30 * improvement_composite
    tier1_min = min(tier1_statuses) if tier1_statuses else None

    class_band, floor_ok, reason = classify(performance_composite, tier1_min)
    # Also enforce Poor floor: any Tier-1 subject < 25 -> Poor
    if tier1_min is not None and tier1_min < FLOOR_RULES["poor_floor_tier1"]:
        class_band = "Poor"
        floor_ok = False
        reason = (
            f"Tier-1 subject min {tier1_min} < {FLOOR_RULES['poor_floor_tier1']} "
            f"(Poor floor rule)"
        )

    return {
        "status_composite": round(status_composite, 2),
        "improvement_composite": round(improvement_composite, 2),
        "performance_composite": round(performance_composite, 2),
        "class_band": class_band,
        "floor_rule_ok": floor_ok,
        "floor_reason": reason,
        "tier1_min": tier1_min,
        "tier_status_means": tier_status_means,
        "tier_improvement_means": tier_improvement_means,
        "quadrant": quadrant(status_composite, improvement_composite),
        "subjects": subject_results,
    }