from fastapi import APIRouter, HTTPException
from app.db.connection import tenant_cursor

router = APIRouter()

@router.get("/gp/{gp_code}")
def get_gp(gp_code: str, tenant_id: str = "11111111-1111-1111-1111-111111111111"):
    with tenant_cursor(tenant_id) as cur:
        cur.execute("""
            SELECT cycle_year, status_composite, improvement_composite,
                   performance_composite, class_band, quadrant
            FROM gp_score WHERE gp_code = %s
            ORDER BY cycle_year DESC LIMIT 1
        """, (gp_code,))
        row = cur.fetchone()
        if not row:
            raise HTTPException(404, "GP not found")
    return {
        "gp_code": gp_code, "cycle_year": row[0],
        "status": float(row[1] or 0),
        "improvement": float(row[2] or 0),
        "performance": float(row[3] or 0),
        "class": row[4], "quadrant": row[5],
    }