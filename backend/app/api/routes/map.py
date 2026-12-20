from fastapi import APIRouter, Query
from app.db.connection import tenant_cursor

router = APIRouter()
DEFAULT_TENANT = "11111111-1111-1111-1111-111111111111"

@router.get("/map/gps")
def map_gps(
    state: str | None = Query(None),
    district: str | None = Query(None),
    class_band: str | None = Query(None, alias="class"),
    limit: int = Query(2000, ge=1, le=50000),
    tenant_id: str = DEFAULT_TENANT,
):
    where = ["g.latitude IS NOT NULL", "g.longitude IS NOT NULL"]
    params = []
    if state:
        where.append("g.state_code = %s"); params.append(state.upper())
    if district:
        where.append("g.district_code = %s"); params.append(district)
    if class_band:
        where.append("gs.class_band = %s"); params.append(class_band)

    sql = f"""
        SELECT g.gp_code, g.name, g.district_code, g.district_name,
               g.block_code, g.block_name, g.state_code,
               g.latitude, g.longitude, g.population, g.households,
               gs.cycle_year, gs.performance_composite, gs.status_composite,
               gs.improvement_composite, gs.class_band, gs.quadrant
        FROM gp g
        LEFT JOIN LATERAL (
            SELECT * FROM gp_score s
            WHERE s.gp_code = g.gp_code
            ORDER BY cycle_year DESC LIMIT 1
        ) gs ON TRUE
        WHERE {' AND '.join(where)}
        ORDER BY gs.performance_composite DESC NULLS LAST
        LIMIT %s
    """
    params.append(limit)

    with tenant_cursor(tenant_id) as cur:
        cur.execute(sql, params)
        rows = cur.fetchall()

    return {
        "count": len(rows),
        "gps": [
            {
                "gp_code": r[0], "name": r[1],
                "district_code": r[2], "district_name": r[3],
                "block_code": r[4], "block_name": r[5],
                "state_code": r[6],
                "latitude": float(r[7]), "longitude": float(r[8]),
                "population": r[9], "households": r[10],
                "cycle_year": r[11],
                "performance": float(r[12] or 0),
                "status": float(r[13] or 0),
                "improvement": float(r[14] or 0),
                "class": r[15] or "Unrated",
                "quadrant": r[16] or "—",
            }
            for r in rows
        ],
    }
