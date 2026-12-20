from fastapi import APIRouter, HTTPException, Query
from app.db.connection import tenant_cursor

router = APIRouter()
DEFAULT_TENANT = "11111111-1111-1111-1111-111111111111"

@router.get("/state/{state_code}/summary")
def state_summary(state_code: str):
    sc = state_code.upper()
    with tenant_cursor(DEFAULT_TENANT) as cur:
        cur.execute("""
            SELECT state_code, gp_count, district_count, avg_performance,
                   avg_status, avg_improvement, excellent_count, good_count,
                   moderate_count, poor_count
            FROM mv_state_summary WHERE state_code = %s
        """, (sc,))
        r = cur.fetchone()
        if not r:
            raise HTTPException(404, "State not found")
        cur.execute("""
            SELECT district_code, district_name, gp_count, avg_performance, avg_status,
                   avg_improvement, excellent_count, good_count, moderate_count, poor_count
            FROM mv_district_summary WHERE state_code = %s
            ORDER BY avg_performance DESC NULLS LAST
        """, (sc,))
        districts = [
            {
                "district_code": d[0], "district_name": d[1],
                "gp_count": d[2],
                "avg_performance": float(d[3] or 0),
                "avg_status": float(d[4] or 0),
                "avg_improvement": float(d[5] or 0),
                "excellent_count": d[6], "good_count": d[7],
                "moderate_count": d[8], "poor_count": d[9],
            }
            for d in cur.fetchall()
        ]
    return {
        "state_code": r[0], "gp_count": r[1], "district_count": r[2],
        "avg_performance": float(r[3] or 0),
        "avg_status": float(r[4] or 0),
        "avg_improvement": float(r[5] or 0),
        "excellent_count": r[6], "good_count": r[7],
        "moderate_count": r[8], "poor_count": r[9],
        "districts": districts,
    }

@router.get("/district/{state_code}/{district_code}")
def district_detail(state_code: str, district_code: str):
    sc = state_code.upper()
    with tenant_cursor(DEFAULT_TENANT) as cur:
        cur.execute("""
            SELECT district_name, gp_count, avg_performance, avg_status, avg_improvement,
                   excellent_count, good_count, moderate_count, poor_count,
                   leader_count, rising_count, stagnant_count, lagging_count
            FROM mv_district_summary
            WHERE state_code = %s AND district_code = %s
        """, (sc, district_code))
        d = cur.fetchone()
        if not d:
            raise HTTPException(404, "District not found")

        cur.execute("""
            SELECT subject_no, tier, avg_score, avg_improvement, gp_count
            FROM mv_subject_district_summary
            WHERE state_code = %s AND district_code = %s
            ORDER BY subject_no
        """, (sc, district_code))
        subjects = [
            {
                "subject_no": s[0], "tier": s[1],
                "avg_score": float(s[2] or 0),
                "avg_improvement": float(s[3] or 0),
                "gp_count": s[4],
            }
            for s in cur.fetchall()
        ]

        cur.execute("""
            SELECT g.gp_code, g.name, gs.performance_composite, gs.status_composite,
                   gs.class_band, gs.quadrant
            FROM gp g
            LEFT JOIN LATERAL (
                SELECT * FROM gp_score s WHERE s.gp_code = g.gp_code
                ORDER BY cycle_year DESC LIMIT 1
            ) gs ON TRUE
            WHERE g.state_code = %s AND g.district_code = %s
            ORDER BY gs.performance_composite DESC NULLS LAST
            LIMIT 30
        """, (sc, district_code))
        gps = [
            {
                "gp_code": g[0], "name": g[1],
                "performance": float(g[2] or 0),
                "status": float(g[3] or 0),
                "class": g[4] or "Unrated",
                "quadrant": g[5] or "—",
            }
            for g in cur.fetchall()
        ]

    return {
        "state_code": sc,
        "district_code": district_code,
        "district_name": d[0],
        "gp_count": d[1],
        "avg_performance": float(d[2] or 0),
        "avg_status": float(d[3] or 0),
        "avg_improvement": float(d[4] or 0),
        "excellent_count": d[5], "good_count": d[6],
        "moderate_count": d[7], "poor_count": d[8],
        "leader_count": d[9], "rising_count": d[10],
        "stagnant_count": d[11], "lagging_count": d[12],
        "subjects": subjects,
        "gps": gps,
    }
