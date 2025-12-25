# admin/db_readonly.py
import os
import psycopg2
import psycopg2.extras

STATEMENT_TIMEOUT_MS = int(os.getenv("STATEMENT_TIMEOUT_MS", "3000"))

def _dsn(prefix: str) -> str:
    return (
        f"host={os.getenv(prefix+'_HOST', 'localhost')} "
        f"port={os.getenv(prefix+'_PORT', '5432')} "
        f"dbname={os.getenv(prefix+'_NAME', 'Job_Market')} "
        f"user={os.getenv(prefix+'_USER', 'app_reader')} "
        f"password={os.getenv(prefix+'_PASSWORD', '')}"
    )

READER_DSN = _dsn("READER_DB")

def query_readonly(sql: str):
    conn = psycopg2.connect(READER_DSN)
    try:
        conn.set_session(readonly=True, autocommit=False)
        with conn:
            with conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor) as cur:
                cur.execute("SET LOCAL statement_timeout = %s;", (STATEMENT_TIMEOUT_MS,))
                cur.execute(sql)
                return cur.fetchall()
    finally:
        conn.close()
