from fastapi import APIRouter, HTTPException, Query
from app.db.connection import tenant_cursor

router = APIRouter()
DEFAULT_TENANT = "11111111-1111-1111-1111-111111111111"

SUBJECT_NAMES = {
    1: "Agriculture & extension",
    2: "Land improvement & soil conservation",
    3: "Minor irrigation & watershed",
    4: "Animal husbandry, dairying & poultry",
    5: "Fisheries",
    6: "Social & farm forestry",
    7: "Minor forest produce",
    8: "Small-scale & food processing",
    9: "Khadi, village & cottage industries",
    10: "Rural housing",
    11: "Drinking water",
    12: "Fuel and fodder",
    13: "Roads, culverts, bridges & waterways",
    14: "Rural electrification",
    15: "Non-conventional energy",
    16: "Poverty alleviation",
    17: "Education (primary & secondary)",
    18: "Technical & vocational training",
    19: "Adult & non-formal education",
    20: "Libraries",
    21: "Cultural activities",
    22: "Markets and fairs",
    23: "Health & sanitation",
    24: "Family & child welfare",
    25: "Women & child development",
    26: "Social welfare (disabled & elderly)",
    27: "SC/ST welfare",
    28: "Public distribution system",
    29: "Maintenance of community assets",
}

TIER_OF = {
    10: 1, 11: 1, 13: 1, 14: 1, 17: 1, 23: 1, 28: 1,
    1: 2, 3: 2, 4: 2, 5: 2, 8: 2, 9: 2, 16: 2, 27: 2,
}


@router.get("/hierarchy/states")
def list_states():
    with tenant_cursor(DEFAULT_TENANT) as cur:
        cur.execute("""
            SELECT g.state_code,
                   COUNT(DISTINCT g.district_code) AS district_count,
                   COUNT(DISTINCT g.gp_code) AS gp_count,
                   ROUND(AVG(gs.performance_composite)::numeric, 2) AS avg_performance,
                   ROUND(AVG(gs.status_composite)::numeric, 2) AS avg_status,
                   ROUND(AVG(gs.improvement_composite)::numeric, 2) AS avg_improvement,
                   COUNT(*) FILTER (WHERE gs.class_band = 'Excellent') AS excellent_count,
                   COUNT(*) FILTER (WHERE gs.class_band = 'Good') AS good_count,
                   COUNT(*) FILTER (WHERE gs.class_band = 'Moderate') AS moderate_count,
                   COUNT(*) FILTER (WHERE gs.class_band = 'Poor') AS poor_count
            FROM gp g
            LEFT JOIN LATERAL (
                SELECT * FROM gp_score s
                WHERE s.gp_code = g.gp_code
                ORDER BY cycle_year DESC LIMIT 1
            ) gs ON TRUE
            GROUP BY g.state_code
            ORDER BY avg_performance DESC NULLS LAST
        """)
        rows = cur.fetchall()
    return {
        "states": [
            {
                "state_code": r[0],
                "district_count": r[1],
                "gp_count": r[2],
                "avg_performance": float(r[3] or 0),
                "avg_status": float(r[4] or 0),
                "avg_improvement": float(r[5] or 0),
                "excellent_count": r[6],
                "good_count": r[7],
                "moderate_count": r[8],
                "poor_count": r[9],
            }
            for r in rows
        ]
    }


@router.get("/hierarchy/state/{state_code}")
def state_hierarchy(state_code: str):
    sc = state_code.upper()
    with tenant_cursor(DEFAULT_TENANT) as cur:
        # overall state score
        cur.execute("""
            SELECT COUNT(DISTINCT g.gp_code) AS gp_count,
                   COUNT(DISTINCT g.district_code) AS district_count,
                   ROUND(AVG(gs.performance_composite)::numeric, 2) AS avg_performance,
                   ROUND(AVG(gs.status_composite)::numeric, 2) AS avg_status,
                   ROUND(AVG(gs.improvement_composite)::numeric, 2) AS avg_improvement
            FROM gp g
            LEFT JOIN LATERAL (
                SELECT * FROM gp_score s
                WHERE s.gp_code = g.gp_code
                ORDER BY cycle_year DESC LIMIT 1
            ) gs ON TRUE
            WHERE g.state_code = %s
        """, (sc,))
        sr = cur.fetchone()
        if not sr or not sr[0]:
            raise HTTPException(404, "State not found")

        # 29 subjects at state level
        cur.execute("""
            SELECT a.subject_no,
                   ROUND(AVG(a.status_score)::numeric, 2) AS avg_score,
                   ROUND(AVG(a.improvement)::numeric, 2) AS avg_improvement,
                   COUNT(*) AS gp_count
            FROM assessment a
            JOIN gp g USING (gp_code)
            WHERE g.state_code = %s
              AND a.cycle_year = (SELECT MAX(cycle_year) FROM assessment)
            GROUP BY a.subject_no
            ORDER BY a.subject_no
        """, (sc,))
        state_subjects = [
            {
                "subject_no": r[0],
                "name": SUBJECT_NAMES.get(r[0], f"Subject {r[0]}"),
                "tier": TIER_OF.get(r[0], 3),
                "score": float(r[1] or 0),
                "improvement": float(r[2] or 0),
                "gp_count": r[3],
            }
            for r in cur.fetchall()
        ]

        # districts with overall scores + 29 subjects per district
        cur.execute("""
            SELECT g.district_code,
                   COALESCE(g.district_name, g.district_code) AS district_name,
                   COUNT(DISTINCT g.gp_code) AS gp_count,
                   ROUND(AVG(gs.performance_composite)::numeric, 2) AS avg_performance,
                   ROUND(AVG(gs.status_composite)::numeric, 2) AS avg_status,
                   ROUND(AVG(gs.improvement_composite)::numeric, 2) AS avg_improvement,
                   COUNT(*) FILTER (WHERE gs.class_band = 'Excellent') AS excellent_count,
                   COUNT(*) FILTER (WHERE gs.class_band = 'Good') AS good_count,
                   COUNT(*) FILTER (WHERE gs.class_band = 'Moderate') AS moderate_count,
                   COUNT(*) FILTER (WHERE gs.class_band = 'Poor') AS poor_count
            FROM gp g
            LEFT JOIN LATERAL (
                SELECT * FROM gp_score s
                WHERE s.gp_code = g.gp_code
                ORDER BY cycle_year DESC LIMIT 1
            ) gs ON TRUE
            WHERE g.state_code = %s
            GROUP BY g.district_code, g.district_name
            ORDER BY avg_performance DESC NULLS LAST
        """, (sc,))
        district_rows = cur.fetchall()

        # district-wise 29 subject averages
        cur.execute("""
            SELECT g.district_code, a.subject_no,
                   ROUND(AVG(a.status_score)::numeric, 2) AS avg_score,
                   ROUND(AVG(a.improvement)::numeric, 2) AS avg_improvement
            FROM assessment a
            JOIN gp g USING (gp_code)
            WHERE g.state_code = %s
              AND a.cycle_year = (SELECT MAX(cycle_year) FROM assessment)
            GROUP BY g.district_code, a.subject_no
            ORDER BY g.district_code, a.subject_no
        """, (sc,))
        district_subject_map = {}
        for r in cur.fetchall():
            district_subject_map.setdefault(r[0], []).append({
                "subject_no": r[1],
                "name": SUBJECT_NAMES.get(r[1], f"Subject {r[1]}"),
                "tier": TIER_OF.get(r[1], 3),
                "score": float(r[2] or 0),
                "improvement": float(r[3] or 0),
            })

    districts = []
    for d in district_rows:
        districts.append({
            "district_code": d[0],
            "district_name": d[1],
            "gp_count": d[2],
            "avg_performance": float(d[3] or 0),
            "avg_status": float(d[4] or 0),
            "avg_improvement": float(d[5] or 0),
            "excellent_count": d[6],
            "good_count": d[7],
            "moderate_count": d[8],
            "poor_count": d[9],
            "subjects": district_subject_map.get(d[0], []),
        })

    return {
        "state_code": sc,
        "gp_count": sr[0],
        "district_count": sr[1],
        "avg_performance": float(sr[2] or 0),
        "avg_status": float(sr[3] or 0),
        "avg_improvement": float(sr[4] or 0),
        "subjects": state_subjects,
        "districts": districts,
    }


@router.get("/hierarchy/district/{state_code}/{district_code}")
def district_hierarchy(state_code: str, district_code: str):
    sc = state_code.upper()
    with tenant_cursor(DEFAULT_TENANT) as cur:
        cur.execute("""
            SELECT COALESCE(g.district_name, %s) AS district_name,
                   COUNT(DISTINCT g.gp_code) AS gp_count,
                   ROUND(AVG(gs.performance_composite)::numeric, 2) AS avg_performance,
                   ROUND(AVG(gs.status_composite)::numeric, 2) AS avg_status,
                   ROUND(AVG(gs.improvement_composite)::numeric, 2) AS avg_improvement
            FROM gp g
            LEFT JOIN LATERAL (
                SELECT * FROM gp_score s
                WHERE s.gp_code = g.gp_code
                ORDER BY cycle_year DESC LIMIT 1
            ) gs ON TRUE
            WHERE g.state_code = %s AND g.district_code = %s
            GROUP BY g.district_name
        """, (district_code, sc, district_code))
        dr = cur.fetchone()
        if not dr or not dr[1]:
            raise HTTPException(404, "District not found")

        # 29 subjects at district level
        cur.execute("""
            SELECT a.subject_no,
                   ROUND(AVG(a.status_score)::numeric, 2) AS avg_score,
                   ROUND(AVG(a.improvement)::numeric, 2) AS avg_improvement,
                   COUNT(*) AS gp_count
            FROM assessment a
            JOIN gp g USING (gp_code)
            WHERE g.state_code = %s AND g.district_code = %s
              AND a.cycle_year = (SELECT MAX(cycle_year) FROM assessment)
            GROUP BY a.subject_no
            ORDER BY a.subject_no
        """, (sc, district_code))
        subjects = [
            {
                "subject_no": r[0],
                "name": SUBJECT_NAMES.get(r[0], f"Subject {r[0]}"),
                "tier": TIER_OF.get(r[0], 3),
                "score": float(r[1] or 0),
                "improvement": float(r[2] or 0),
                "gp_count": r[3],
            }
            for r in cur.fetchall()
        ]

        # blocks in district
        cur.execute("""
            SELECT COALESCE(g.block_code, 'UNMAPPED') AS block_code,
                   COALESCE(g.block_name, g.block_code, 'Unmapped') AS block_name,
                   COUNT(DISTINCT g.gp_code) AS gp_count,
                   ROUND(AVG(gs.performance_composite)::numeric, 2) AS avg_performance,
                   ROUND(AVG(gs.status_composite)::numeric, 2) AS avg_status,
                   ROUND(AVG(gs.improvement_composite)::numeric, 2) AS avg_improvement
            FROM gp g
            LEFT JOIN LATERAL (
                SELECT * FROM gp_score s
                WHERE s.gp_code = g.gp_code
                ORDER BY cycle_year DESC LIMIT 1
            ) gs ON TRUE
            WHERE g.state_code = %s AND g.district_code = %s
            GROUP BY g.block_code, g.block_name
            ORDER BY avg_performance DESC NULLS LAST
        """, (sc, district_code))
        blocks = [
            {
                "block_code": b[0],
                "block_name": b[1],
                "gp_count": b[2],
                "avg_performance": float(b[3] or 0),
                "avg_status": float(b[4] or 0),
                "avg_improvement": float(b[5] or 0),
            }
            for b in cur.fetchall()
        ]

        # all GPs in district
        cur.execute("""
            SELECT g.gp_code, g.name, g.block_code, g.block_name,
                   gs.performance_composite, gs.status_composite,
                   gs.improvement_composite, gs.class_band, gs.quadrant
            FROM gp g
            LEFT JOIN LATERAL (
                SELECT * FROM gp_score s
                WHERE s.gp_code = g.gp_code
                ORDER BY cycle_year DESC LIMIT 1
            ) gs ON TRUE
            WHERE g.state_code = %s AND g.district_code = %s
            ORDER BY gs.performance_composite DESC NULLS LAST
        """, (sc, district_code))
        gps = [
            {
                "gp_code": g[0],
                "name": g[1],
                "block_code": g[2],
                "block_name": g[3],
                "performance": float(g[4] or 0),
                "status": float(g[5] or 0),
                "improvement": float(g[6] or 0),
                "class": g[7] or "Unrated",
                "quadrant": g[8] or "—",
            }
            for g in cur.fetchall()
        ]

        # 29 subjects per GP in this district (for local breakdown)
        cur.execute("""
            SELECT g.gp_code, a.subject_no,
                   a.status_score, a.improvement, a.class_band
            FROM assessment a
            JOIN gp g USING (gp_code)
            WHERE g.state_code = %s AND g.district_code = %s
              AND a.cycle_year = (SELECT MAX(cycle_year) FROM assessment)
            ORDER BY g.gp_code, a.subject_no
        """, (sc, district_code))
        gp_subject_map = {}
        for r in cur.fetchall():
            gp_subject_map.setdefault(r[0], []).append({
                "subject_no": r[1],
                "name": SUBJECT_NAMES.get(r[1], f"Subject {r[1]}"),
                "tier": TIER_OF.get(r[1], 3),
                "score": float(r[2] or 0),
                "improvement": float(r[3] or 0),
                "class_band": r[4] or "Moderate",
            })
        for g in gps:
            g["subjects"] = gp_subject_map.get(g["gp_code"], [])

    return {
        "state_code": sc,
        "district_code": district_code,
        "district_name": dr[0],
        "gp_count": dr[1],
        "avg_performance": float(dr[2] or 0),
        "avg_status": float(dr[3] or 0),
        "avg_improvement": float(dr[4] or 0),
        "subjects": subjects,
        "blocks": blocks,
        "gps": gps,
    }
