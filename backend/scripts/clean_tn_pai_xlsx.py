import pandas as pd
import csv

SRC = "/app/data/tn_pai.xlsx"
DST = "/app/data/tn_pai_clean.csv"

THEME_TO_SUBJECT = {
    "T1 - Poverty Free and Enhanced Livelihoods Panchayat": 16,
    "T2 - Healthy Panchayat": 23,
    "T3 - Child Friendly Panchayat": 17,
    "T4 - Water Sufficient Panchayat": 11,
    "T5 - Clean and Green Panchayat": 6,
    "T6 - Self-sufficient Infrastructure in Panchayat": 13,
    "T7 - Socially Just and Socially Secured Panchayat": 27,
    "T8 - Panchayat with Good Governance": 29,
    "T9 - Women Friendly Panchayat": 25,
}

SUBCOMP = {16:"1.1",23:"23.1",17:"17.1",11:"11.1",6:"6.1",13:"13.1",27:"27.1",29:"29.1",25:"25.1"}

df = pd.read_excel(SRC, header=1)
df.columns = [str(c).strip() for c in df.columns]
print("Columns:", list(df.columns))

df = df[df["State Name"].astype(str).str.strip().str.lower() == "tamil nadu"]

rows_out = []
for _, r in df.iterrows():
    gp_name = str(r.get("GP Name","")).strip()
    district = str(r.get("District Name","")).strip()
    block = str(r.get("Block Name","")).strip()
    overall = r.get("Overall PAI Score")

    for theme_col, subject_no in THEME_TO_SUBJECT.items():
        score = r.get(theme_col)
        if pd.isna(score):
            continue
        grade = r.get(theme_col + "-Grade", "")

        rows_out.append({
            "gp_name": gp_name,
            "district_name": district,
            "block_name": block,
            "overall_pai": overall,
            "subject_no": subject_no,
            "sub_component_id": SUBCOMP.get(subject_no, f"{subject_no}.1"),
            "sub_component_name": theme_col,
            "sub_component_weight": 0.5,
            "indicator_id": f"PAI-S{subject_no:02d}",
            "indicator_name": theme_col,
            "unit": "score",
            "raw_value": score,
            "target_value": 100,
            "normalised_score": score,
            "source_type": "P",
            "evidence_ref": f"PAI 2.0 portal · {grade}",
            "problem_summary": "",
            "improvement_summary": "",
            "scheme_code": "",
            "attribution_tier": "",
        })

fields = list(rows_out[0].keys()) if rows_out else []
with open(DST, "w", newline="", encoding="utf-8") as out:
    w = csv.DictWriter(out, fieldnames=fields)
    w.writeheader()
    for row in rows_out:
        w.writerow(row)

print(f"Wrote {len(rows_out)} PAI rows -> {DST}")
