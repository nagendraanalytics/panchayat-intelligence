import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import psycopg
from app.config import settings

TENANT_ID = "11111111-1111-1111-1111-111111111111"

with psycopg.connect(settings.DATABASE_URL) as conn:
    with conn.cursor() as cur:
        cur.execute('''
            INSERT INTO tenant (tenant_id, code, name, state_code)
            VALUES (%s, 'IN-MH', 'Maharashtra', 'MH')
            ON CONFLICT (code) DO NOTHING
        ''', (TENANT_ID,))
    conn.commit()
print("Seeded tenant:", TENANT_ID)