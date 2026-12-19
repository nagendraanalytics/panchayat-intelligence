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
            # set_config accepts bind parameters; SET LOCAL does not.
            cur.execute("SELECT set_config('app.tenant_id', %s, true)", (tenant_id,))
        yield conn.cursor()
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()