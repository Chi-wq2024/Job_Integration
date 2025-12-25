from flask import Blueprint, request, jsonify
import jwt
import datetime
import os

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")

JWT_SECRET = os.getenv("JWT_SECRET")
JWT_ALGORITHM = os.getenv("JWT_ALGORITHM", "HS256")
JWT_EXPIRE_DAYS = 7

@auth_bp.route("/email-login", methods=["POST", "OPTIONS"])
def email_login():
    # ✅ 1) 先處理 preflight：不要讀 JSON
    if request.method == "OPTIONS":
        return ("", 204)

    # ✅ 2) 再處理 POST：讀 JSON（記得 force/silent 避免 415）
    data = request.get_json(silent=True) or {}
    email = data.get("email")

    if not email:
        return jsonify({"error": "Email required"}), 400

    name = email.split("@")[0]

    payload = {
        "sub": email,          # 建議放唯一識別（暫用 email）
    "email": email,
    "name": name,
    "role": "admin",       # ✅ 開發先寫死 admin，之後再查 DB 決定
    "exp": datetime.datetime.utcnow() + datetime.timedelta(days=JWT_EXPIRE_DAYS),
    "iat": datetime.datetime.utcnow(),
    }
    token = jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)
    
    print("AUTH USING JWT_SECRET =", repr(os.getenv("JWT_SECRET")))
    print("AUTH JWT_SECRET VAR   =", repr(JWT_SECRET))


    # ✅ 你前端是 5173，不是 3000
    redirect_url = (
        "http://localhost:5173"
        f"?login_status=success"
        f"&token={token}"
        f"&name={name}"
    )

    return jsonify({"redirect_url": redirect_url})
