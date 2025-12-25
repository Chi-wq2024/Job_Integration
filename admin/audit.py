import os
import psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv

load_dotenv()

def _build_admin_dsn() -> str:
    host = os.getenv("DB_HOST", "localhost")
    port = os.getenv("DB_PORT", "5432")
    name = os.getenv("DB_NAME", "")
    user = os.getenv("DB_USER", "")
    pwd  = os.getenv("DB_PASSWORD", "")

    # psycopg2 DSN 格式：key=value key=value ...
    return f"host={host} port={port} dbname={name} user={user} password={pwd}"

def exec_admin_sql(sql: str, params=None):
    """
    DEMO 用：允許 SELECT/INSERT/UPDATE/DELETE。
    回傳格式統一：
      - SELECT: { "rowCount": N, "rows": [ {...}, ... ] }
      - DML:    { "rowCount": affected_rows, "rows": [] }
    """
    dsn = _build_admin_dsn()
    conn = psycopg2.connect(dsn)
    try:
        conn.autocommit = True
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute(sql, params)

            # SELECT 會有 description，INSERT/UPDATE/DELETE 通常沒有
            if cur.description:
                rows = cur.fetchall()
                return {"rowCount": len(rows), "rows": rows}
            else:
                return {"rowCount": cur.rowcount, "rows": []}
    finally:
        conn.close()
