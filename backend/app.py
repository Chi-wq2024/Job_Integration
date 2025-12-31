from dotenv import load_dotenv
load_dotenv()

from flask import Flask
from flask_cors import CORS

# 既有功能
from apis.routes import (
    areas_blueprint, 
    jobs_blueprint,
    members_blueprint,
    admin_blueprint,
    auth_blueprint
)

def create_app():
    app = Flask(__name__)

    # CORS（給前端 Vite 5173）
    CORS(app)

    # 註冊既有 blueprints
    app.register_blueprint(areas_blueprint)
    app.register_blueprint(jobs_blueprint)
    app.register_blueprint(members_blueprint)
    app.register_blueprint(admin_blueprint)
    app.register_blueprint(auth_blueprint)

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
