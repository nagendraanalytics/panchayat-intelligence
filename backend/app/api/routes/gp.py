from fastapi import APIRouter, HTTPException
from app.db.connection import tenant_cursor

router = APIRouter()
DEFAULT_TENANT = "11111111-1111-1111-1111-111111111111"

@router.get("/gp/{gp_code}")
def get_gp(gp_code: str, tenant_id: str = DEFAULT_TENANT):
    with tenant_cursor(tenant_id) as cur:
        # latest overview
        cur.execute("""
            SELECT cycle_year, status_composite, improvement_composite,
                   performance_composite, class_band, quadrant
            FROM gp_score WHERE gp_code = %s
            ORDER BY cycle_year DESC LIMIT 1
        """, (gp_code,))
        row = cur.fetchone()
        if not row:
            raise HTTPException(404, "GP not found")

        cycle_year = row[0]

        # subjects for latest cycle
        cur.execute("""
            SELECT subject_no, status_score, improvement, tier, class_band
            FROM assessment
            WHERE gp_code = %s AND cycle_year = %s
            ORDER BY subject_no
        """, (gp_code, cycle_year))
        subjects = [
            {
                "subject_no": r[0],
                "name": f"Subject {r[0]}",
                "score": float(r[1] or 0),
                "improvement": float(r[2] or 0),
                "tier": int(r[3] or 3),
                "class_band": r[4] or "Moderate",
            }
            for r in cur.fetchall()
        ]

        # history (all cycles)
        cur.execute("""
            SELECT cycle_year, performance_composite, status_composite, improvement_composite
            FROM gp_score WHERE gp_code = %s ORDER BY cycle_year ASC
        """, (gp_code,))
        history = [
            {
                "cycle_year": r[0],
                "performance": float(r[1] or 0),
                "status": float(r[2] or 0),
                "improvement": float(r[3] or 0),
            }
            for r in cur.fetchall()
        ]

        # attribution (if table populated)
        attribution = []
        try:
            cur.execute("""
                SELECT scheme_code, subject_no, AVG(evidence_tier), COUNT(*)
                FROM attribution_record
                WHERE gp_code = %s
                GROUP BY scheme_code, subject_no
                ORDER BY 3 DESC
                LIMIT 10
            """, (gp_code,))
            attribution = [
                {
                    "scheme": r[0] or f"Subject {r[1]}",
                    "subject_no": r[1],
                    "evidence_tier": float(r[2] or 0),
                    "count": r[3],
                }
                for r in cur.fetchall()
            ]
        except Exception:
            attribution = []

    return {
        "gp_code": gp_code,
        "cycle_year": cycle_year,
        "status": float(row[1] or 0),
        "improvement": float(row[2] or 0),
        "performance": float(row[3] or 0),
        "class": row[4],
        "quadrant": row[5],
        "subjects": subjects,
        "history": history,
        "attribution": attribution,
    }