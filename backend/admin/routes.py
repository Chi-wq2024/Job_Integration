# admin/routes.py
from flask import Blueprint, request, jsonify
import os
from dotenv import load_dotenv

load_dotenv()

from admin.jwt_guard import require_roles
from admin.db_readonly import query_readonly   # 安全版（只讀）
from admin.audit import exec_admin_sql      # === CHANGED: DEMO 可寫 ===

admin_bp = Blueprint("admin_bp", __name__, url_prefix="/api/admin")

DEMO_MODE = os.getenv("DEMO_MODE", "false").lower() == "true"   # === CHANGED ===

# 你原本可能是 require_roles("admin","dba","teacher")
# DEMO 可以先用 admin 才能進來，避免完全公開（期末也比較像系統）
@admin_bp.route("/sql", methods=["POST"])
@require_roles("admin")  # 你可改成 @require_roles() 表示只要登入即可
def run_admin_sql():
    data = request.get_json(silent=True) or {}
    sql = (data.get("sql") or "").strip()

    if not sql:
        return jsonify({"error": "SQL required"}), 400

    # === 可選：避免一次丟多句（demo 也比較不容易搞壞）===
    # 若你真的要一次多句，可把這段拿掉
    if ";" in sql.strip().rstrip(";"):
        return jsonify({"error": "Only one SQL statement is allowed in demo mode"}), 400

    # === CHANGED: DEMO_MODE 時允許增刪改查 ===
    try:
        if DEMO_MODE:
            result = exec_admin_sql(sql)
            # 你之前有自動 LIMIT 200 的行為，這邊保留原樣（不強制加 LIMIT）
            return jsonify({
                "sql": sql,
                "rowCount": result["rowCount"],
                "rows": result["rows"]
            }), 200

        # === 安全版：只讀 + 只允許 SELECT（你原本的邏輯可以放回來）===
        # 這裡示範：仍然走 query_readonly
        result = query_readonly(sql)
        return jsonify({
            "sql": sql,
            "rowCount": result["rowCount"],
            "rows": result["rows"]
        }), 200

    except Exception:
        # demo 階段先把錯誤印出來方便修
        import traceback
        traceback.print_exc()
        return jsonify({"error": "Query failed"}), 500
