from flask import Flask
from flask_cors import CORS

from backend.apis.routes import (
    areas_blueprint, 
    jobs_blueprint,
    members_blueprint,
    admin_blueprint
)

def create_app():
    app = Flask(__name__)
    CORS(app)
    
    app.register_blueprint(areas_blueprint)
    app.register_blueprint(jobs_blueprint)
    app.register_blueprint(members_blueprint)
    app.register_blueprint(admin_blueprint)
    
    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)