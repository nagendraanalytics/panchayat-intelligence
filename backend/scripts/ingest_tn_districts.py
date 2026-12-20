import sys, os, csv, argparse
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import psycopg
from app.config import settings

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", required=True)
    args = ap.parse_args()

    rows = []
    with open(args.csv, newline="", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            code = (r.get("district_code") or "").strip()
            if not code:
                continue
            rows.append((
                code,
                (r.get("district_name") or "").strip(),
                (r.get("short_name") or "").strip(),
                (r.get("state_code") or "TN").strip().upper(),
                (r.get("census2001_code") or "").strip() or None,
                (r.get("census2011_code") or "").strip() or None,
            ))

    with psycopg.connect(settings.DATABASE_URL) as conn:
        with conn.cursor() as cur:
            cur.executemany("""
                INSERT INTO district (district_code, district_name, short_name, state_code, census2001_code, census2011_code)
                VALUES (%s,%s,%s,%s,%s,%s)
                ON CONFLICT (district_code) DO UPDATE SET
                    district_name = EXCLUDED.district_name,
                    short_name = EXCLUDED.short_name,
                    state_code = EXCLUDED.state_code,
                    census2001_code = EXCLUDED.census2001_code,
                    census2011_code = EXCLUDED.census2011_code
            """, rows)
        conn.commit()
    print(f"Ingested {len(rows)} TN districts")

if __name__ == "__main__":
    main()
