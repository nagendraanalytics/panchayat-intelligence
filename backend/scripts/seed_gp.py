import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import psycopg
from app.config import settings

TENANT_ID = "11111111-1111-1111-1111-111111111111"
GP_CODE = "LGD-999999"

with psycopg.connect(settings.DATABASE_URL) as conn:
    with conn.cursor() as cur:
        cur.execute("""
            INSERT INTO gp (gp_code, tenant_id, name, block_code, district_code,
                            state_code, population, households)
            VALUES (%s, %s, 'Rampur', 'BLK-01', 'DIST-01', 'MH', 4120, 820)
            ON CONFLICT (gp_code) DO NOTHING
        """, (GP_CODE, TENANT_ID))
        cur.execute("""
            INSERT INTO gp_score (gp_code, tenant_id, cycle_year,
                status_composite, improvement_composite, performance_composite,
                class_band, quadrant, floor_rule_ok)
            VALUES (%s, %s, 2025, 77, 81, 78.2, 'Good', 'Rising', TRUE)
            ON CONFLICT (gp_code, cycle_year) DO NOTHING
        """, (GP_CODE, TENANT_ID))
    conn.commit()
print("Seeded GP:", GP_CODE)
import psycopg
from app.config import settings

TENANT_ID = "11111111-1111-1111-1111-111111111111"
GP_CODE = "LGD-999999"

with psycopg.connect(settings.DATABASE_URL) as conn:
    with conn.cursor() as cur:
        cur.execute('''
            INSERT INTO gp (gp_code, tenant_id, name, block_code, district_code,
                            state_code, population, households)
            VALUES (%s, %s, 'Rampur', 'BLK-01', 'DIST-01', 'MH', 4120, 820)
            ON CONFLICT (gp_code) DO NOTHING
        ''', (GP_CODE, TENANT_ID))
        cur.execute('''
            INSERT INTO gp_score (gp_code, tenant_id, cycle_year,
                status_composite, improvement_composite, performance_composite,
                class_band, quadrant, floor_rule_ok)
            VALUES (%s, %s, 2025, 77, 81, 78.2, 'Good', 'Rising', TRUE)
            ON CONFLICT (gp_code, cycle_year) DO NOTHING
        ''', (GP_CODE, TENANT_ID))
    conn.commit()
print("Seeded GP:", GP_CODE)