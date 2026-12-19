"""
Deterministic scoring ASTs and anchor tables (PR 1).

Templates implemented:
- Subject 1: Agriculture (parcel/farmer-based)
- Subject 11: Drinking Water (source/household/scheme-based)
- Subject 17: Education (child/school-based)

Conventions:
- Anchors: [(x0, y0), (x1, y1), ...] ascending x; linear interpolation.
- Direction: + (higher is better) or - (higher is worse; inverted).
"""

from typing import TypedDict, Literal


class IndicatorSpec(TypedDict):
    id: str
    name: str
    unit: str
    direction: Literal["+", "-"]
    anchors: list[tuple[float, float]]
    source: str


class SubComponentSpec(TypedDict):
    id: str
    name: str
    weight: float
    indicators: list[IndicatorSpec]


class SubjectSpec(TypedDict):
    subject_no: int
    name: str
    tier: int
    weight_points: float
    sub_components: list[SubComponentSpec]


# ---------------------------------------------------------------------------
# TIER WEIGHTS (total: Tier1 = 50%, Tier2 = 30%, Tier3 = 20%)
# ---------------------------------------------------------------------------
TIER_WEIGHTS: dict[int, float] = {
    1: 0.50,
    2: 0.30,
    3: 0.20,
}

# Floor rule thresholds on Tier-1 subject status scores
FLOOR_RULES = {
    "excellent_min_tier1": 60.0,
    "good_min_tier1": 45.0,
    "poor_floor_tier1": 25.0,
}

# Composite bands
CLASS_BANDS = {
    "excellent": 80.0,
    "good": 60.0,
    "moderate": 40.0,
}

# Quadrant thresholds
QUADRANT_IMPROVEMENT_CUTOFF = 50.0
QUADRANT_STATUS_CUTOFF = 60.0


# ---------------------------------------------------------------------------
# SUBJECT 1: AGRICULTURE (Tier 2, 3.75 pts)
# ---------------------------------------------------------------------------
SUBJECT_1: SubjectSpec = {
    "subject_no": 1,
    "name": "Agriculture, including agricultural extension",
    "tier": 2,
    "weight_points": 3.75,
    "sub_components": [
        {
            "id": "1.1",
            "name": "Land use and cultivated area",
            "weight": 0.10,
            "indicators": [
                {
                    "id": "S01-I01",
                    "name": "Net sown area as % of cultivable area",
                    "unit": "%",
                    "direction": "+",
                    "anchors": [(40, 0), (55, 40), (70, 60), (85, 80), (95, 100)],
                    "source": "R",
                },
                {
                    "id": "S01-I02",
                    "name": "Cropping intensity",
                    "unit": "ratio",
                    "direction": "+",
                    "anchors": [(100, 0), (120, 40), (140, 60), (170, 80), (200, 100)],
                    "source": "P",
                },
                {
                    "id": "S01-I03",
                    "name": "Fallow land as % of net sown area",
                    "unit": "%",
                    "direction": "-",
                    "anchors": [(5, 100), (10, 80), (20, 60), (30, 40), (40, 0)],
                    "source": "R",
                },
            ],
        },
        {
            "id": "1.2",
            "name": "Irrigation coverage and source",
            "weight": 0.15,
            "indicators": [
                {
                    "id": "S01-I04",
                    "name": "% net sown area irrigated",
                    "unit": "%",
                    "direction": "+",
                    "anchors": [(20, 0), (40, 40), (60, 60), (80, 80), (85, 100)],
                    "source": "P",
                },
                {
                    "id": "S01-I05",
                    "name": "Irrigation adequacy through critical stages",
                    "unit": "%",
                    "direction": "+",
                    "anchors": [(25, 0), (50, 40), (70, 60), (90, 80), (90, 100)],
                    "source": "H",
                },
            ],
        },
        {
            "id": "1.3",
            "name": "Crop profile and diversification",
            "weight": 0.10,
            "indicators": [
                {
                    "id": "S01-I07",
                    "name": "% area under high-value crops",
                    "unit": "%",
                    "direction": "+",
                    "anchors": [(10, 0), (20, 40), (35, 60), (50, 80), (50, 100)],
                    "source": "P",
                },
            ],
        },
        {
            "id": "1.4",
            "name": "Soil health and land quality",
            "weight": 0.15,
            "indicators": [
                {
                    "id": "S01-I10",
                    "name": "% farmers holding Soil Health Card",
                    "unit": "%",
                    "direction": "+",
                    "anchors": [(20, 0), (40, 40), (60, 60), (80, 80), (85, 100)],
                    "source": "P",
                },
                {
                    "id": "S01-I11",
                    "name": "% area affected by degradation",
                    "unit": "%",
                    "direction": "-",
                    "anchors": [(5, 100), (10, 80), (20, 60), (35, 40), (50, 0)],
                    "source": "P",
                },
            ],
        },
        {
            "id": "1.5",
            "name": "Input access and adoption",
            "weight": 0.10,
            "indicators": [
                {
                    "id": "S01-I17",
                    "name": "% farmers with institutional credit (KCC)",
                    "unit": "%",
                    "direction": "+",
                    "anchors": [(25, 0), (45, 40), (60, 60), (80, 80), (85, 100)],
                    "source": "P",
                },
            ],
        },
        {
            "id": "1.6",
            "name": "Extension and advisory reach",
            "weight": 0.10,
            "indicators": [
                {
                    "id": "S01-I18",
                    "name": "% farmer HH reached by extension",
                    "unit": "%",
                    "direction": "+",
                    "anchors": [(20, 0), (40, 40), (60, 60), (80, 80), (85, 100)],
                    "source": "R",
                },
            ],
        },
        {
            "id": "1.7",
            "name": "Production and productivity",
            "weight": 0.15,
            "indicators": [
                {
                    "id": "S01-I22",
                    "name": "Production trend over 3 years (score)",
                    "unit": "index",
                    "direction": "+",
                    "anchors": [(0, 0), (40, 40), (60, 60), (80, 80), (100, 100)],
                    "source": "P",
                },
            ],
        },
        {
            "id": "1.8",
            "name": "Post-harvest and market linkage",
            "weight": 0.10,
            "indicators": [
                {
                    "id": "S01-I24",
                    "name": "% produce sold through organised channels",
                    "unit": "%",
                    "direction": "+",
                    "anchors": [(10, 0), (25, 40), (40, 60), (60, 80), (60, 100)],
                    "source": "H",
                },
            ],
        },
        {
            "id": "1.9",
            "name": "Problems and constraints (inverse)",
            "weight": 0.10,
            "indicators": [
                {
                    "id": "S01-I27",
                    "name": "Problem battery average prevalence",
                    "unit": "%",
                    "direction": "-",
                    "anchors": [(10, 100), (20, 80), (35, 60), (50, 40), (60, 0)],
                    "source": "H",
                },
            ],
        },
        {
            "id": "1.10",
            "name": "Current improvements and interventions",
            "weight": 0.05,
            "indicators": [
                {
                    "id": "S01-I28",
                    "name": "New interventions in 3 years",
                    "unit": "count",
                    "direction": "+",
                    "anchors": [(0, 0), (1, 40), (2.5, 60), (4.5, 80), (6, 100)],
                    "source": "R",
                },
            ],
        },
    ],
}


# ---------------------------------------------------------------------------
# SUBJECT 11: DRINKING WATER (Tier 1, 7.14 pts)
# ---------------------------------------------------------------------------
SUBJECT_11: SubjectSpec = {
    "subject_no": 11,
    "name": "Drinking water",
    "tier": 1,
    "weight_points": 7.14,
    "sub_components": [
        {
            "id": "11.1",
            "name": "Water source inventory and adequacy",
            "weight": 0.15,
            "indicators": [
                {
                    "id": "S11-I02",
                    "name": "% sources in Class A or B",
                    "unit": "%",
                    "direction": "+",
                    "anchors": [(20, 0), (40, 40), (60, 60), (80, 80), (85, 100)],
                    "source": "F",
                },
            ],
        },
        {
            "id": "11.2",
            "name": "Household coverage and access",
            "weight": 0.20,
            "indicators": [
                {
                    "id": "S11-I04",
                    "name": "% households with FHTC",
                    "unit": "%",
                    "direction": "+",
                    "anchors": [(25, 0), (50, 40), (70, 60), (90, 80), (95, 100)],
                    "source": "P",
                },
                {
                    "id": "S11-I07",
                    "name": "Average supply duration",
                    "unit": "hrs/day",
                    "direction": "+",
                    "anchors": [(0.5, 0), (1, 40), (2, 60), (4, 80), (8, 100)],
                    "source": "R",
                },
            ],
        },
        {
            "id": "11.3",
            "name": "Water quality and safety",
            "weight": 0.15,
            "indicators": [
                {
                    "id": "S11-I09",
                    "name": "% samples meeting IS 10500 norms",
                    "unit": "%",
                    "direction": "+",
                    "anchors": [(40, 0), (60, 40), (75, 60), (90, 80), (95, 100)],
                    "source": "P",
                },
            ],
        },
        {
            "id": "11.4",
            "name": "Scheme functionality",
            "weight": 0.15,
            "indicators": [
                {
                    "id": "S11-I13",
                    "name": "% piped schemes Class A or B",
                    "unit": "%",
                    "direction": "+",
                    "anchors": [(25, 0), (45, 40), (65, 60), (85, 80), (90, 100)],
                    "source": "F",
                },
            ],
        },
        {
            "id": "11.5",
            "name": "O&M, tariff and institutions",
            "weight": 0.10,
            "indicators": [
                {
                    "id": "S11-I18",
                    "name": "% households paying water tariff",
                    "unit": "%",
                    "direction": "+",
                    "anchors": [(10, 0), (30, 40), (50, 60), (75, 80), (80, 100)],
                    "source": "R",
                },
            ],
        },
        {
            "id": "11.6",
            "name": "Source sustainability",
            "weight": 0.10,
            "indicators": [
                {
                    "id": "S11-I24",
                    "name": "% recharge structures functional vs plan",
                    "unit": "%",
                    "direction": "+",
                    "anchors": [(20, 0), (40, 40), (60, 60), (80, 80), (85, 100)],
                    "source": "F",
                },
            ],
        },
        {
            "id": "11.7",
            "name": "Problems and constraints (inverse)",
            "weight": 0.10,
            "indicators": [
                {
                    "id": "S11-I28",
                    "name": "Problem battery average prevalence",
                    "unit": "%",
                    "direction": "-",
                    "anchors": [(10, 100), (20, 80), (35, 60), (50, 40), (60, 0)],
                    "source": "H",
                },
            ],
        },
        {
            "id": "11.8",
            "name": "Current improvements",
            "weight": 0.05,
            "indicators": [
                {
                    "id": "S11-I29",
                    "name": "New water interventions in 3 years",
                    "unit": "count",
                    "direction": "+",
                    "anchors": [(0, 0), (1, 40), (2.5, 60), (4.5, 80), (6, 100)],
                    "source": "R",
                },
            ],
        },
    ],
}


# ---------------------------------------------------------------------------
# SUBJECT 17: EDUCATION (Tier 1, 7.14 pts)
# ---------------------------------------------------------------------------
SUBJECT_17: SubjectSpec = {
    "subject_no": 17,
    "name": "Education, including primary and secondary schools",
    "tier": 1,
    "weight_points": 7.14,
    "sub_components": [
        {
            "id": "17.1",
            "name": "Enrolment and access",
            "weight": 0.15,
            "indicators": [
                {
                    "id": "S17-I01",
                    "name": "% children 6â€“14 attending >=80%",
                    "unit": "%",
                    "direction": "+",
                    "anchors": [(40, 0), (55, 40), (70, 60), (85, 80), (90, 100)],
                    "source": "P",
                },
            ],
        },
        {
            "id": "17.2",
            "name": "Retention and transition",
            "weight": 0.15,
            "indicators": [
                {
                    "id": "S17-I05",
                    "name": "Grade 1->5 retention rate",
                    "unit": "%",
                    "direction": "+",
                    "anchors": [(60, 0), (70, 40), (80, 60), (90, 80), (95, 100)],
                    "source": "P",
                },
            ],
        },
        {
            "id": "17.3",
            "name": "School infrastructure",
            "weight": 0.15,
            "indicators": [
                {
                    "id": "S17-I10",
                    "name": "% schools Class A or B",
                    "unit": "%",
                    "direction": "+",
                    "anchors": [(20, 0), (40, 40), (60, 60), (80, 80), (90, 100)],
                    "source": "F",
                },
            ],
        },
        {
            "id": "17.4",
            "name": "Teachers",
            "weight": 0.15,
            "indicators": [
                {
                    "id": "S17-I17",
                    "name": "Teacher attendance rate",
                    "unit": "%",
                    "direction": "+",
                    "anchors": [(60, 0), (70, 40), (80, 60), (90, 80), (95, 100)],
                    "source": "R",
                },
            ],
        },
        {
            "id": "17.5",
            "name": "Learning outcomes",
            "weight": 0.15,
            "indicators": [
                {
                    "id": "S17-I21",
                    "name": "% Grade 3 foundational literacy",
                    "unit": "%",
                    "direction": "+",
                    "anchors": [(30, 0), (45, 40), (60, 60), (80, 80), (85, 100)],
                    "source": "P",
                },
            ],
        },
        {
            "id": "17.6",
            "name": "SMC and governance",
            "weight": 0.10,
            "indicators": [
                {
                    "id": "S17-I27",
                    "name": "SMC meetings held (of 12)",
                    "unit": "count",
                    "direction": "+",
                    "anchors": [(2, 0), (4, 40), (7, 60), (10, 80), (12, 100)],
                    "source": "R",
                },
            ],
        },
        {
            "id": "17.7",
            "name": "PM POSHAN and health",
            "weight": 0.05,
            "indicators": [
                {
                    "id": "S17-I31",
                    "name": "% schools serving MDM all school days",
                    "unit": "%",
                    "direction": "+",
                    "anchors": [(50, 0), (70, 40), (85, 60), (95, 80), (98, 100)],
                    "source": "P",
                },
            ],
        },
        {
            "id": "17.8",
            "name": "Problems and constraints (inverse)",
            "weight": 0.05,
            "indicators": [
                {
                    "id": "S17-I36",
                    "name": "Problem battery average prevalence",
                    "unit": "%",
                    "direction": "-",
                    "anchors": [(10, 100), (20, 80), (35, 60), (50, 40), (60, 0)],
                    "source": "H",
                },
            ],
        },
        {
            "id": "17.9",
            "name": "Current improvements",
            "weight": 0.05,
            "indicators": [
                {
                    "id": "S17-I37",
                    "name": "New education interventions in 3 years",
                    "unit": "count",
                    "direction": "+",
                    "anchors": [(0, 0), (1, 40), (2.5, 60), (4.5, 80), (6, 100)],
                    "source": "R",
                },
            ],
        },
    ],
}



# ---------------------------------------------------------------------------
# SUBJECT 10: RURAL HOUSING (Tier 1, 7.14 pts)
# ---------------------------------------------------------------------------
SUBJECT_10: SubjectSpec = {
    "subject_no": 10,
    "name": "Rural housing",
    "tier": 1,
    "weight_points": 7.14,
    "sub_components": [
        {
            "id": "10.1",
            "name": "PMAY-G progress",
            "weight": 0.25,
            "indicators": [
                {
                    "id": "S10-I01",
                    "name": "% sanctioned PMAY-G houses completed",
                    "unit": "%",
                    "direction": "+",
                    "anchors": [(25, 0), (50, 40), (70, 60), (90, 80), (95, 100)],
                    "source": "P",
                },
            ],
        },
        {
            "id": "10.2",
            "name": "Pucca house coverage",
            "weight": 0.25,
            "indicators": [
                {
                    "id": "S10-I02",
                    "name": "% eligible HH with pucca house",
                    "unit": "%",
                    "direction": "+",
                    "anchors": [(30, 0), (50, 40), (70, 60), (85, 80), (90, 100)],
                    "source": "P",
                },
            ],
        },
        {
            "id": "10.3",
            "name": "Convergence (toilet + power + water)",
            "weight": 0.20,
            "indicators": [
                {
                    "id": "S10-I03",
                    "name": "% completed houses with toilet+power+water",
                    "unit": "%",
                    "direction": "+",
                    "anchors": [(30, 0), (50, 40), (70, 60), (90, 80), (95, 100)],
                    "source": "P",
                },
            ],
        },
        {
            "id": "10.4",
            "name": "Housing quality",
            "weight": 0.15,
            "indicators": [
                {
                    "id": "S10-I04",
                    "name": "% houses with safe structure + ventilation",
                    "unit": "%",
                    "direction": "+",
                    "anchors": [(30, 0), (50, 40), (70, 60), (85, 80), (90, 100)],
                    "source": "F",
                },
            ],
        },
        {
            "id": "10.5",
            "name": "Problems and constraints (inverse)",
            "weight": 0.10,
            "indicators": [
                {
                    "id": "S10-I05",
                    "name": "% HH reporting land/fund/quality problem",
                    "unit": "%",
                    "direction": "-",
                    "anchors": [(5, 100), (15, 80), (30, 60), (45, 40), (60, 0)],
                    "source": "H",
                },
            ],
        },
        {
            "id": "10.6",
            "name": "Current improvements",
            "weight": 0.05,
            "indicators": [
                {
                    "id": "S10-I06",
                    "name": "New housing interventions in 3 years",
                    "unit": "count",
                    "direction": "+",
                    "anchors": [(0, 0), (1, 40), (2.5, 60), (4.5, 80), (6, 100)],
                    "source": "R",
                },
            ],
        },
    ],
}


# ---------------------------------------------------------------------------
# SUBJECT 13: ROADS, CULVERTS, BRIDGES, WATERWAYS (Tier 1, 7.14 pts)
# ---------------------------------------------------------------------------
SUBJECT_13: SubjectSpec = {
    "subject_no": 13,
    "name": "Roads, culverts, bridges, ferries, waterways and other means of communication",
    "tier": 1,
    "weight_points": 7.14,
    "sub_components": [
        {
            "id": "13.1",
            "name": "Habitation connectivity",
            "weight": 0.25,
            "indicators": [
                {
                    "id": "S13-I01",
                    "name": "% habitations with all-weather road",
                    "unit": "%",
                    "direction": "+",
                    "anchors": [(30, 0), (50, 40), (70, 60), (90, 80), (95, 100)],
                    "source": "P",
                },
            ],
        },
        {
            "id": "13.2",
            "name": "Road condition",
            "weight": 0.20,
            "indicators": [
                {
                    "id": "S13-I02",
                    "name": "% GP road length in good condition",
                    "unit": "%",
                    "direction": "+",
                    "anchors": [(30, 0), (50, 40), (70, 60), (90, 80), (90, 100)],
                    "source": "F",
                },
            ],
        },
        {
            "id": "13.3",
            "name": "Culverts and bridges",
            "weight": 0.15,
            "indicators": [
                {
                    "id": "S13-I03",
                    "name": "% culverts/bridges functional and safe",
                    "unit": "%",
                    "direction": "+",
                    "anchors": [(30, 0), (50, 40), (70, 60), (90, 80), (95, 100)],
                    "source": "F",
                },
            ],
        },
        {
            "id": "13.4",
            "name": "Waterways and ferries",
            "weight": 0.10,
            "indicators": [
                {
                    "id": "S13-I04",
                    "name": "Waterways/ferries functional and safe (index)",
                    "unit": "index",
                    "direction": "+",
                    "anchors": [(0, 0), (40, 40), (60, 60), (80, 80), (100, 100)],
                    "source": "F",
                },
            ],
        },
        {
            "id": "13.5",
            "name": "Maintenance regime",
            "weight": 0.15,
            "indicators": [
                {
                    "id": "S13-I05",
                    "name": "O&M plan and funds in place (index)",
                    "unit": "index",
                    "direction": "+",
                    "anchors": [(0, 0), (40, 40), (60, 60), (80, 80), (100, 100)],
                    "source": "R",
                },
            ],
        },
        {
            "id": "13.6",
            "name": "Problems and constraints (inverse)",
            "weight": 0.10,
            "indicators": [
                {
                    "id": "S13-I06",
                    "name": "% segments with waterlogging/encroachment",
                    "unit": "%",
                    "direction": "-",
                    "anchors": [(5, 100), (10, 80), (20, 60), (35, 40), (50, 0)],
                    "source": "F",
                },
            ],
        },
        {
            "id": "13.7",
            "name": "Current improvements",
            "weight": 0.05,
            "indicators": [
                {
                    "id": "S13-I07",
                    "name": "New connectivity works in 3 years",
                    "unit": "count",
                    "direction": "+",
                    "anchors": [(0, 0), (1, 40), (2.5, 60), (4.5, 80), (6, 100)],
                    "source": "R",
                },
            ],
        },
    ],
}


# ---------------------------------------------------------------------------
# SUBJECT 14: RURAL ELECTRIFICATION (Tier 1, 7.14 pts)
# ---------------------------------------------------------------------------
SUBJECT_14: SubjectSpec = {
    "subject_no": 14,
    "name": "Rural electrification, including distribution of electricity",
    "tier": 1,
    "weight_points": 7.14,
    "sub_components": [
        {
            "id": "14.1",
            "name": "Household electrification",
            "weight": 0.30,
            "indicators": [
                {
                    "id": "S14-I01",
                    "name": "% households electrified",
                    "unit": "%",
                    "direction": "+",
                    "anchors": [(50, 0), (70, 40), (85, 60), (95, 80), (98, 100)],
                    "source": "P",
                },
            ],
        },
        {
            "id": "14.2",
            "name": "Street lighting",
            "weight": 0.20,
            "indicators": [
                {
                    "id": "S14-I02",
                    "name": "% street lights functional",
                    "unit": "%",
                    "direction": "+",
                    "anchors": [(25, 0), (50, 40), (70, 60), (90, 80), (95, 100)],
                    "source": "F",
                },
            ],
        },
        {
            "id": "14.3",
            "name": "Supply quality",
            "weight": 0.20,
            "indicators": [
                {
                    "id": "S14-I03",
                    "name": "Average supply hours/day",
                    "unit": "hrs/day",
                    "direction": "+",
                    "anchors": [(4, 0), (8, 40), (12, 60), (18, 80), (18, 100)],
                    "source": "P",
                },
            ],
        },
        {
            "id": "14.4",
            "name": "Connection quality",
            "weight": 0.15,
            "indicators": [
                {
                    "id": "S14-I05",
                    "name": "% HH with legal metered connection",
                    "unit": "%",
                    "direction": "+",
                    "anchors": [(40, 0), (60, 40), (75, 60), (90, 80), (95, 100)],
                    "source": "P",
                },
            ],
        },
        {
            "id": "14.5",
            "name": "Problems and constraints (inverse)",
            "weight": 0.10,
            "indicators": [
                {
                    "id": "S14-I06",
                    "name": "% HH reporting outage/low voltage/dues",
                    "unit": "%",
                    "direction": "-",
                    "anchors": [(5, 100), (15, 80), (30, 60), (45, 40), (60, 0)],
                    "source": "H",
                },
            ],
        },
        {
            "id": "14.6",
            "name": "Current improvements",
            "weight": 0.05,
            "indicators": [
                {
                    "id": "S14-I07",
                    "name": "New connections/street lights in 3 yrs (%)",
                    "unit": "%",
                    "direction": "+",
                    "anchors": [(0, 0), (10, 40), (25, 60), (50, 80), (50, 100)],
                    "source": "P",
                },
            ],
        },
    ],
}


# ---------------------------------------------------------------------------
# SUBJECT 23: HEALTH AND SANITATION (Tier 1, 7.14 pts)
# ---------------------------------------------------------------------------
SUBJECT_23: SubjectSpec = {
    "subject_no": 23,
    "name": "Health and sanitation, including hospitals, primary health centres and dispensaries",
    "tier": 1,
    "weight_points": 7.14,
    "sub_components": [
        {
            "id": "23.1",
            "name": "Sanitation coverage",
            "weight": 0.20,
            "indicators": [
                {
                    "id": "S23-I01",
                    "name": "% HH with functional toilet",
                    "unit": "%",
                    "direction": "+",
                    "anchors": [(40, 0), (60, 40), (75, 60), (90, 80), (95, 100)],
                    "source": "P",
                },
            ],
        },
        {
            "id": "23.2",
            "name": "ODF / SLWM status",
            "weight": 0.15,
            "indicators": [
                {
                    "id": "S23-I02",
                    "name": "ODF status (index 0-100)",
                    "unit": "index",
                    "direction": "+",
                    "anchors": [(0, 0), (25, 40), (50, 60), (75, 80), (100, 100)],
                    "source": "P",
                },
            ],
        },
        {
            "id": "23.3",
            "name": "Immunisation and health outcomes",
            "weight": 0.20,
            "indicators": [
                {
                    "id": "S23-I03",
                    "name": "% children fully immunised",
                    "unit": "%",
                    "direction": "+",
                    "anchors": [(50, 0), (70, 40), (85, 60), (95, 80), (95, 100)],
                    "source": "P",
                },
            ],
        },
        {
            "id": "23.4",
            "name": "Facility functionality",
            "weight": 0.20,
            "indicators": [
                {
                    "id": "S23-I05",
                    "name": "SC/PHC functionality (index 0-100)",
                    "unit": "index",
                    "direction": "+",
                    "anchors": [(0, 0), (40, 40), (60, 60), (80, 80), (100, 100)],
                    "source": "F",
                },
            ],
        },
        {
            "id": "23.5",
            "name": "VHSNC and oversight",
            "weight": 0.10,
            "indicators": [
                {
                    "id": "S23-I06",
                    "name": "VHSNC meetings held (of 12)",
                    "unit": "count",
                    "direction": "+",
                    "anchors": [(2, 0), (4, 40), (7, 60), (10, 80), (12, 100)],
                    "source": "R",
                },
            ],
        },
        {
            "id": "23.6",
            "name": "Problems and constraints (inverse)",
            "weight": 0.10,
            "indicators": [
                {
                    "id": "S23-I07",
                    "name": "% HH reporting staff vacancy/drug shortage/open defecation",
                    "unit": "%",
                    "direction": "-",
                    "anchors": [(5, 100), (10, 80), (20, 60), (35, 40), (50, 0)],
                    "source": "H",
                },
            ],
        },
        {
            "id": "23.7",
            "name": "Current improvements",
            "weight": 0.05,
            "indicators": [
                {
                    "id": "S23-I08",
                    "name": "New sanitation/health interventions in 3 years",
                    "unit": "count",
                    "direction": "+",
                    "anchors": [(0, 0), (1, 40), (2.5, 60), (4.5, 80), (6, 100)],
                    "source": "R",
                },
            ],
        },
    ],
}


# ---------------------------------------------------------------------------
# SUBJECT 28: PUBLIC DISTRIBUTION SYSTEM (Tier 1, 7.14 pts)
# ---------------------------------------------------------------------------
SUBJECT_28: SubjectSpec = {
    "subject_no": 28,
    "name": "Public distribution system",
    "tier": 1,
    "weight_points": 7.14,
    "sub_components": [
        {
            "id": "28.1",
            "name": "Card coverage and seeding",
            "weight": 0.25,
            "indicators": [
                {
                    "id": "S28-I01",
                    "name": "% ration cards Aadhaar-seeded and active",
                    "unit": "%",
                    "direction": "+",
                    "anchors": [(50, 0), (70, 40), (85, 60), (95, 80), (98, 100)],
                    "source": "P",
                },
            ],
        },
        {
            "id": "28.2",
            "name": "FPS transactions",
            "weight": 0.20,
            "indicators": [
                {
                    "id": "S28-I02",
                    "name": "% FPS transactions via ePoS",
                    "unit": "%",
                    "direction": "+",
                    "anchors": [(50, 0), (70, 40), (85, 60), (95, 80), (98, 100)],
                    "source": "P",
                },
            ],
        },
        {
            "id": "28.3",
            "name": "Entitlement delivery",
            "weight": 0.20,
            "indicators": [
                {
                    "id": "S28-I03",
                    "name": "% HH receiving full entitled quantity",
                    "unit": "%",
                    "direction": "+",
                    "anchors": [(50, 0), (70, 40), (85, 60), (95, 80), (95, 100)],
                    "source": "H",
                },
            ],
        },
        {
            "id": "28.4",
            "name": "Oversight and social audit",
            "weight": 0.15,
            "indicators": [
                {
                    "id": "S28-I04",
                    "name": "FPS committee inspections + social audit",
                    "unit": "count",
                    "direction": "+",
                    "anchors": [(0, 0), (1, 40), (2, 60), (3.5, 80), (4, 100)],
                    "source": "R",
                },
            ],
        },
        {
            "id": "28.5",
            "name": "Problems and constraints (inverse)",
            "weight": 0.15,
            "indicators": [
                {
                    "id": "S28-I05",
                    "name": "% HH reporting short quantity/poor quality/denial",
                    "unit": "%",
                    "direction": "-",
                    "anchors": [(5, 100), (10, 80), (20, 60), (35, 40), (50, 0)],
                    "source": "H",
                },
            ],
        },
        {
            "id": "28.6",
            "name": "Current improvements",
            "weight": 0.05,
            "indicators": [
                {
                    "id": "S28-I06",
                    "name": "New PDS reforms in 3 years (ONORC, ePoS, display)",
                    "unit": "count",
                    "direction": "+",
                    "anchors": [(0, 0), (1, 40), (2, 60), (3, 80), (4, 100)],
                    "source": "R",
                },
            ],
        },
    ],
}

# ---------------------------------------------------------------------------
# SUBJECT REGISTRY (all Tier-1 subjects 10, 11, 13, 14, 17, 23, 28 + 1)
# ---------------------------------------------------------------------------

SUBJECT_REGISTRY: dict[int, SubjectSpec] = {
    1: SUBJECT_1,
    10: SUBJECT_10,
    11: SUBJECT_11,
    13: SUBJECT_13,
    14: SUBJECT_14,
    17: SUBJECT_17,
    23: SUBJECT_23,
    28: SUBJECT_28,
}
