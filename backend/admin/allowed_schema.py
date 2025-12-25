ALLOWED_SCHEMA = {
    "members": {"id", "email", "created_at"},  # 先放必要欄位，越少越安全
    "jobs": {"id", "title", "company", "city", "created_at"},
    "areas": {"id", "city", "district"},
    "member_job_favorites": {"member_id", "job_id", "created_at"},
}

MAX_LIMIT = 200
STATEMENT_TIMEOUT_MS = 3000
