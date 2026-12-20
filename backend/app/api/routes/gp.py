from fastapi import APIRouter, HTTPException
from app.db.connection import tenant_cursor

router = APIRouter()
DEFAULT_TENANT = "11111111-1111-1111-1111-111111111111"

SUBJECT_NAMES = {
    1: "Agriculture", 2: "Land improvement", 3: "Minor irrigation", 4: "Animal husbandry",
    5: "Fisheries", 6: "Forestry", 7: "Minor forest produce", 8: "Small-scale industries",
    9: "Khadi & cottage", 10: "Rural housing", 11: "Drinking water", 12: "Fuel & fodder",
    13: "Roads & connectivity", 14: "Rural electrification", 15: "Non-conventional energy",
    16: "Poverty alleviation", 17: "Education", 18: "Vocational training", 19: "Adult education",
    20: "Libraries", 21: "Cultural activities", 22: "Markets & fairs", 23: "Health & sanitation",
    24: "Family & child welfare", 25: "Women & child dev", 26: "Social welfare", 27: "SC/ST welfare",
    28: "Public distribution", 29: "Community assets",
}

@router.get("/gp/{gp_code}")
def get_gp(gp_code: str, tenant_id: str = DEFAULT_TENANT):
    with tenant_cursor(tenant_id) as cur:
        cur.execute("""
            SELECT g.gp_code, g.name, g.district_name, g.block_name, g.state_code,
                   g.latitude, g.longitude, g.population, g.households,
                   gs.cycle_year, gs.status_composite, gs.improvement_composite,
                   gs.performance_composite, gs.class_band, gs.quadrant
            FROM gp g
            LEFT JOIN LATERAL (
                SELECT * FROM gp_score s WHERE s.gp_code = g.gp_code
                ORDER BY cycle_year DESC LIMIT 1
            ) gs ON TRUE
            WHERE g.gp_code = %s
        """, (gp_code,))
        row = cur.fetchone()
        if not row:
            raise HTTPException(404, "GP not found")

        cycle_year = row[9] or 2025

        cur.execute("""
            SELECT subject_no, status_score, improvement, tier, class_band
            FROM assessment WHERE gp_code = %s AND cycle_year = %s
            ORDER BY subject_no
        """, (gp_code, cycle_year))
        subjects = [
            {
                "subject_no": r[0],
                "name": SUBJECT_NAMES.get(r[0], f"Subject {r[0]}"),
                "score": float(r[1] or 0),
                "improvement": float(r[2] or 0),
                "tier": int(r[3] or 3),
                "class_band": r[4] or "Moderate",
            }
            for r in cur.fetchall()
        ]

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

        attribution = []
        try:
            cur.execute("""
                SELECT scheme_code, subject_no, AVG(evidence_tier), COUNT(*)
                FROM attribution_record WHERE gp_code = %s
                GROUP BY scheme_code, subject_no ORDER BY 3 DESC LIMIT 10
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
            pass

    return {
        "gp_code": row[0], "name": row[1],
        "district_name": row[2], "block_name": row[3], "state_code": row[4],
        "latitude": row[5], "longitude": row[6],
        "population": row[7], "households": row[8],
        "cycle_year": cycle_year,
        "status": float(row[10] or 0),
        "improvement": float(row[11] or 0),
        "performance": float(row[12] or 0),
        "class": row[13] or "Unrated",
        "quadrant": row[14] or "—",
        "subjects": subjects,
        "history": history,
        "attribution": attribution,
    }
