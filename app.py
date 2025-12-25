from dotenv import load_dotenv
load_dotenv()

from flask import Flask
from flask_cors import CORS

# 🔑 auth blueprint
from backend.apis.auth import auth_bp

# 既有功能
from backend.apis.routes import (
    areas_blueprint, 
    jobs_blueprint,
    members_blueprint,
    admin_blueprint
)

from admin.routes import admin_bp

def create_app():
    app = Flask(__name__)
    
    app.register_blueprint(admin_bp, url_prefix="/api/admin")

    # CORS（給前端 Vite 5173）
    CORS(app, resources={r"/*": {"origins": ["http://localhost:5173"]}})

    # 註冊既有 blueprints
    app.register_blueprint(areas_blueprint)
    app.register_blueprint(jobs_blueprint)
    app.register_blueprint(members_blueprint)
    app.register_blueprint(admin_blueprint)

    # ✅ 註冊 auth（/auth/email-login）
    app.register_blueprint(auth_bp)

    # ✅ 測試用路由
    @app.get("/ping")
    def ping():
        return "pong"

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
