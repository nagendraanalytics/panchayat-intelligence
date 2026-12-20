import sys, os, csv, argparse
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import psycopg
from app.config import settings

DEFAULT_TENANT = "11111111-1111-1111-1111-111111111111"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", required=True)
    ap.add_argument("--tenant", default=DEFAULT_TENANT)
    args = ap.parse_args()

    rows = []
    with open(args.csv, newline="", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            gp_code = (r.get("gp_code") or r.get("gp_lgd_code") or r.get("LGD_Code") or "").strip()
            if not gp_code:
                continue
            rows.append((
                gp_code,
                args.tenant,
                (r.get("gp_name") or r.get("Panchayat_Name") or r.get("name") or gp_code).strip(),
                r.get("block_code") or r.get("Block_Code"),
                r.get("district_code") or r.get("District_Code"),
                (r.get("state_code") or r.get("State_Code") or "NA")[:2],
                str(r.get("pesa_flag", r.get("PESA", ""))).strip().lower() in ("1", "true", "yes", "y"),
                int(float(r["population"])) if r.get("population") else None,
                int(float(r["households"])) if r.get("households") else None,
                float(r["latitude"]) if r.get("latitude") else None,
                float(r["longitude"]) if r.get("longitude") else None,
                r.get("district_name") or r.get("District_Name"),
                r.get("block_name") or r.get("Block_Name"),
            ))

    with psycopg.connect(settings.DATABASE_URL) as conn:
        with conn.cursor() as cur:
            cur.executemany("""
                INSERT INTO gp (gp_code, tenant_id, name, block_code, district_code, state_code,
                                pesa_flag, population, households, latitude, longitude, district_name, block_name)
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
                ON CONFLICT (gp_code) DO UPDATE SET
                    name = EXCLUDED.name,
                    block_code = EXCLUDED.block_code,
                    district_code = EXCLUDED.district_code,
                    state_code = EXCLUDED.state_code,
                    pesa_flag = EXCLUDED.pesa_flag,
                    population = COALESCE(EXCLUDED.population, gp.population),
                    households = COALESCE(EXCLUDED.households, gp.households),
                    latitude = COALESCE(EXCLUDED.latitude, gp.latitude),
                    longitude = COALESCE(EXCLUDED.longitude, gp.longitude),
                    district_name = COALESCE(EXCLUDED.district_name, gp.district_name),
                    block_name = COALESCE(EXCLUDED.block_name, gp.block_name)
            """, rows)
        conn.commit()
    print(f"Ingested {len(rows)} GPs from {args.csv}")

if __name__ == "__main__":
    main()
