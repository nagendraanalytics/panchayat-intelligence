from fastapi import APIRouter
from app.db.connection import tenant_cursor

router = APIRouter()
DEFAULT_TENANT = "11111111-1111-1111-1111-111111111111"

@router.get("/gp/{gp_code}/subject/{subject_no}")
def get_subject_detail(gp_code: str, subject_no: int, tenant_id: str = DEFAULT_TENANT):
    with tenant_cursor(tenant_id) as cur:
        cur.execute("""
            SELECT status_score, improvement, tier, class_band
            FROM assessment
            WHERE gp_code = %s AND subject_no = %s
            ORDER BY cycle_year DESC LIMIT 1
        """, (gp_code, subject_no))
        sub_row = cur.fetchone()
        subject_score = float(sub_row[0] or 0) if sub_row else 0
        subject_improvement = float(sub_row[1] or 0) if sub_row else 0
        subject_tier = int(sub_row[2] or 3) if sub_row else 3
        subject_class = sub_row[3] if sub_row else "Moderate"

        cur.execute("""
            SELECT sub_component_id, sub_component_name, sub_component_weight,
                   indicator_id, indicator_name, unit, raw_value, target_value,
                   normalised_score, source_type, evidence_ref,
                   problem_summary, improvement_summary, scheme_code, attribution_tier
            FROM indicator_value
            WHERE gp_code = %s AND subject_no = %s
            ORDER BY sub_component_id, indicator_id
        """, (gp_code, subject_no))
        rows = cur.fetchall()

    sub_components = {}
    for r in rows:
        sc_id = r[0] or f"{subject_no}.1"
        if sc_id not in sub_components:
            sub_components[sc_id] = {
                "sub_component_id": sc_id,
                "name": r[1] or "Core sub-component",
                "weight": float(r[2] or 0),
                "indicators": [],
            }
        sub_components[sc_id]["indicators"].append({
            "indicator_id": r[3],
            "name": r[4],
            "unit": r[5],
            "raw_value": float(r[6]) if r[6] is not None else None,
            "target_value": float(r[7]) if r[7] is not None else None,
            "score": float(r[8]) if r[8] is not None else None,
            "source_type": r[9],
            "evidence_ref": r[10],
            "problem": r[11],
            "improvement": r[12],
            "scheme": r[13],
            "attribution_tier": float(r[14]) if r[14] is not None else None,
        })

    return {
        "gp_code": gp_code,
        "subject_no": subject_no,
        "score": subject_score,
        "improvement": subject_improvement,
        "tier": subject_tier,
        "class_band": subject_class,
        "sub_components": list(sub_components.values()),
    }
