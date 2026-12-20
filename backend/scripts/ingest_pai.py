import sys, os, csv, argparse, hashlib
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import psycopg
from app.config import settings

DEFAULT_TENANT = "11111111-1111-1111-1111-111111111111"

PAI_THEME_TO_SUBJECT = {
    "Healthy Panchayat": 23,
    "Child-Friendly Panchayat": 17,
    "Water Sufficient Panchayat": 11,
    "Clean and Green Panchayat": 6,
    "Poverty Free Panchayat": 16,
    "Socially Just Panchayat": 27,
    "Good Governance": 29,
    "Women Friendly Panchayat": 25,
    "Self-Sufficient Infrastructure": 13,
}

def pick_subject(r):
    if r.get("subject_no"):
        return int(float(r["subject_no"]))
    theme = (r.get("theme") or r.get("Theme") or "").strip()
    return PAI_THEME_TO_SUBJECT.get(theme, 29)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", required=True)
    ap.add_argument("--tenant", default=DEFAULT_TENANT)
    args = ap.parse_args()

    rows = []
    with open(args.csv, newline="", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            gp_code = (r.get("gp_code") or r.get("LGD_Code") or "").strip()
            if not gp_code:
                continue
            year = int(float(r.get("cycle_year") or r.get("year") or 2025))
            sub = pick_subject(r)
            ind_name = (r.get("indicator_name") or r.get("Indicator_Name") or "PAI indicator").strip()
            ind_id = (r.get("indicator_id") or r.get("Indicator_Code")
                      or f"S{sub:02d}-P{hashlib.md5(ind_name.encode()).hexdigest()[:4].upper()}").strip()
            raw = r.get("raw_value") or r.get("value")
            target = r.get("target_value")
            score = r.get("normalised_score") or r.get("score")
            rows.append((
                args.tenant, gp_code, year, sub,
                r.get("sub_component_id") or f"{sub}.1",
                r.get("sub_component_name") or r.get("theme") or "PAI sub-component",
                float(r.get("sub_component_weight") or 0.5),
                ind_id, ind_name, r.get("unit") or "%",
                float(raw) if raw not in (None, "") else None,
                float(target) if target not in (None, "") else 95.0,
                float(score) if score not in (None, "") else None,
                (r.get("source_type") or "P")[:1],
                r.get("evidence_ref") or "PAI 2.0 portal",
                r.get("problem_summary") or r.get("problem"),
                r.get("improvement_summary") or r.get("improvement"),
                r.get("scheme_code"),
                float(r["attribution_tier"]) if r.get("attribution_tier") not in (None, "") else None,
            ))

    with psycopg.connect(settings.DATABASE_URL) as conn:
        with conn.cursor() as cur:
            cur.executemany("""
                INSERT INTO indicator_value
                (tenant_id, gp_code, cycle_year, subject_no, sub_component_id, sub_component_name, sub_component_weight,
                 indicator_id, indicator_name, unit, raw_value, target_value, normalised_score, source_type,
                 evidence_ref, problem_summary, improvement_summary, scheme_code, attribution_tier)
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
                ON CONFLICT (gp_code, cycle_year, indicator_id) DO UPDATE SET
                    subject_no = EXCLUDED.subject_no,
                    sub_component_id = EXCLUDED.sub_component_id,
                    sub_component_name = EXCLUDED.sub_component_name,
                    raw_value = EXCLUDED.raw_value,
                    target_value = EXCLUDED.target_value,
                    normalised_score = EXCLUDED.normalised_score,
                    source_type = EXCLUDED.source_type,
                    evidence_ref = EXCLUDED.evidence_ref,
                    problem_summary = EXCLUDED.problem_summary,
                    improvement_summary = EXCLUDED.improvement_summary,
                    scheme_code = EXCLUDED.scheme_code,
                    attribution_tier = EXCLUDED.attribution_tier
            """, rows)
        conn.commit()
    print(f"Ingested {len(rows)} indicator rows from {args.csv}")

if __name__ == "__main__":
    main()
