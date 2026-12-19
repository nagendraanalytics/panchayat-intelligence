import psycopg
from contextlib import contextmanager
from app.config import settings

def check_db():
    try:
        with psycopg.connect(settings.DATABASE_URL) as c:
            with c.cursor() as cur:
                cur.execute("SELECT 1")
        return "ok"
    except Exception as e:
        return f"error: {e}"

@contextmanager
def tenant_cursor(tenant_id: str):
    conn = psycopg.connect(settings.DATABASE_URL)
    try:
        with conn.cursor() as cur:
            cur.execute("SET LOCAL app.tenant_id = %s", (tenant_id,))
        yield conn.cursor()
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()