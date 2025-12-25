# admin/jwt_guard.py
import os
import jwt
from functools import wraps
from flask import request, abort, g
from dotenv import load_dotenv

load_dotenv()

def require_roles(*roles):
    def deco(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            auth = request.headers.get("Authorization", "")
            if not auth.startswith("Bearer "):
                abort(401, "Missing Bearer token")

            token = auth.split(" ", 1)[1].strip()

            secret = os.getenv("JWT_SECRET", "")
            alg = os.getenv("JWT_ALGORITHM", "HS256")
            demo_mode = os.getenv("DEMO_MODE", "false").lower() == "true"  # === CHANGED ===

            try:
                payload = jwt.decode(token, secret, algorithms=[alg])
            except Exception:
                abort(401, "Invalid token")

            g.user = {
                "sub": payload.get("sub"),
                "email": payload.get("email"),
                "name": payload.get("name"),
                "role": payload.get("role", ""),
            }

            # === CHANGED: DEMO_MODE 時不檢查角色 ===
            if (not demo_mode) and roles:
                if g.user["role"] not in roles:
                    abort(403, "Forbidden")

            return fn(*args, **kwargs)
        return wrapper
    return deco
