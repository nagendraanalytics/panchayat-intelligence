import pandas as pd
import csv

SRC = "/app/data/tn_pai_2023_24.csv"
DST = "/app/data/tn_pai_2023_24_clean.csv"

THEMES = {
    "t1_poverty_free_and_enhanced_livelihoods_panchayat_score": 16,
    "t2_healthy_panchayat_score": 23,
    "t3_child_friendly_panchayat_score": 17,
    "t4_water_sufficient_panchayat_score": 11,
    "t5_clean_and_green_panchayat_score": 6,
    "t6_self_sufficient_infrastructure_in_panchayat_score": 13,
    "t7_socially_just_and_socially_secured_panchayat_score": 27,
    "t8_panchayat_with_good_governance_score": 29,
    "t9_women_friendly_panchayat_score": 25,
}

df = pd.read_csv(SRC, low_memory=False)

rows = []
for _, r in df.iterrows():
    gp_code = str(r.get("gp_code", "")).strip()
    if not gp_code:
        continue
    for col, sub_no in THEMES.items():
        val = r.get(col)
        if pd.isna(val) or val == "":
            continue
        rows.append({
            "gp_code": gp_code,
            "subject_no": sub_no,
            "sub_component_id": f"{sub_no}.1",
            "sub_component_name": col,
            "sub_component_weight": 0.5,
            "indicator_id": f"PAI-S{sub_no:02d}",
            "indicator_name": col,
            "unit": "score",
            "raw_value": val,
            "target_value": 100,
            "normalised_score": val,
            "source_type": "P",
            "evidence_ref": "PAI 2.0 portal (2023-2024)",
            "cycle_year": 2025,
        })

fields = list(rows[0].keys()) if rows else []
with open(DST, "w", newline="", encoding="utf-8") as out:
    w = csv.DictWriter(out, fieldnames=fields)
    w.writeheader()
    for row in rows:
        w.writerow(row)

print(f"Wrote {len(rows)} PAI rows -> {DST}")
