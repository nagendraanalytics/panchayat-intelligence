import sys, os, argparse
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import psycopg
from app.config import settings

DEFAULT_TENANT = "11111111-1111-1111-1111-111111111111"

TIER_OF = {
    10:1,11:1,13:1,14:1,17:1,23:1,28:1,
    1:2,3:2,4:2,5:2,8:2,9:2,16:2,27:2,
}
TIER_WEIGHTS = {1:0.50, 2:0.30, 3:0.20}

PAI_SUBJECTS = {6, 11, 13, 16, 17, 23, 25, 27, 29}

def tier_for(sub): return TIER_OF.get(sub, 3)

def class_band(score, tier1_min):
    if score >= 80:
        return ("Excellent", True) if (tier1_min is None or tier1_min >= 60) else ("Good", False)
    if score >= 60:
        return ("Good", True) if (tier1_min is None or tier1_min >= 45) else ("Moderate", False)
    if score >= 40:
        return ("Moderate", True)
    return ("Poor", True)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--year", type=int, default=2025)
    ap.add_argument("--state", default=None)
    ap.add_argument("--district", default=None)
    ap.add_argument("--tenant", default=DEFAULT_TENANT)
    args = ap.parse_args()

    where = ["iv.cycle_year = %s"]
    params = [args.year]
    if args.state:
        where.append("g.state_code = %s"); params.append(args.state)
    if args.district:
        where.append("g.district_code = %s"); params.append(args.district)

    sql = f"""
        WITH gp_flags AS (
            SELECT g.gp_code,
                   BOOL_OR(iv.indicator_id LIKE 'PAI-%%') AS has_pai
            FROM gp g
            JOIN indicator_value iv ON iv.gp_code = g.gp_code
            WHERE iv.cycle_year = %s
              {'AND g.state_code = %s' if args.state else ''}
              {'AND g.district_code = %s' if args.district else ''}
            GROUP BY g.gp_code
        )
        SELECT g.gp_code, iv.subject_no,
               AVG(COALESCE(iv.normalised_score, 0)) AS sub_score,
               f.has_pai
        FROM indicator_value iv
        JOIN gp g ON g.gp_code = iv.gp_code
        JOIN gp_flags f ON f.gp_code = g.gp_code
        WHERE {' AND '.join(where)}
          AND (
                (f.has_pai AND iv.indicator_id LIKE 'PAI-%%')
             OR (NOT f.has_pai)
          )
        GROUP BY g.gp_code, iv.subject_no, f.has_pai
        ORDER BY g.gp_code, iv.subject_no
    """

    # For state/district filters, the params also appear inside gp_flags
    qparams = [args.year]
    if args.state:
        qparams.append(args.state)
    if args.district:
        qparams.append(args.district)
    qparams.extend(params)

    with psycopg.connect(settings.DATABASE_URL) as conn:
        with conn.cursor() as cur:
            cur.execute(sql, qparams)
            rows = cur.fetchall()

        by_gp = {}
        for gp_code, sub_no, sub_score, has_pai in rows:
            by_gp.setdefault(gp_code, {"has_pai": has_pai, "subs": []})["subs"].append((int(sub_no), float(sub_score or 0)))

        assessment_rows = []
        gp_score_rows = []
        for gp_code, info in by_gp.items():
            subs = info["subs"]
            tier_vals = {1: [], 2: [], 3: []}
            tier1_min = None
            for sub_no, score in subs:
                t = tier_for(sub_no)
                tier_vals[t].append(score)
                if t == 1:
                    tier1_min = score if tier1_min is None else min(tier1_min, score)
                assessment_rows.append((
                    args.tenant, gp_code, args.year, sub_no,
                    round(score, 2), round(score * 0.8, 2), t,
                    "Excellent" if score >= 80 else ("Good" if score >= 60 else ("Moderate" if score >= 40 else "Poor"))
                ))
            means = {t: (sum(v)/len(v) if v else None) for t, v in tier_vals.items()}
            active = {t: TIER_WEIGHTS[t] for t in means if means[t] is not None}
            total_w = sum(active.values()) or 1
            status = sum(means[t]*active[t] for t in active) / total_w
            improvement = status * 0.8
            perf = 0.7 * status + 0.3 * improvement
            band, floor_ok = class_band(perf, tier1_min)
            quad = "Leader" if status >= 60 and improvement >= 50 else (
                "Rising" if improvement >= 50 else ("Stagnant" if status >= 60 else "Lagging"))
            gp_score_rows.append((
                gp_code, args.tenant, args.year,
                round(status, 2), round(improvement, 2), round(perf, 2),
                band, quad, floor_ok
            ))

        with conn.cursor() as cur:
            cur.executemany("""
                INSERT INTO assessment (tenant_id, gp_code, cycle_year, subject_no, status_score, improvement, tier, class_band)
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
                ON CONFLICT (gp_code, cycle_year, subject_no) DO UPDATE SET
                    status_score = EXCLUDED.status_score,
                    improvement = EXCLUDED.improvement,
                    tier = EXCLUDED.tier,
                    class_band = EXCLUDED.class_band
            """, assessment_rows)

            cur.executemany("""
                INSERT INTO gp_score (gp_code, tenant_id, cycle_year, status_composite, improvement_composite,
                                      performance_composite, class_band, quadrant, floor_rule_ok)
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
                ON CONFLICT (gp_code, cycle_year) DO UPDATE SET
                    status_composite = EXCLUDED.status_composite,
                    improvement_composite = EXCLUDED.improvement_composite,
                    performance_composite = EXCLUDED.performance_composite,
                    class_band = EXCLUDED.class_band,
                    quadrant = EXCLUDED.quadrant,
                    floor_rule_ok = EXCLUDED.floor_rule_ok
            """, gp_score_rows)
        conn.commit()
    print(f"Scored {len(gp_score_rows)} GPs, {len(assessment_rows)} subject rows for {args.year}")

if __name__ == "__main__":
    main()
