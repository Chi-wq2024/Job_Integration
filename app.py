from flask import Flask

from app.apis.routes import areas_blueprint

def create_app():
    app = Flask(__name__)
    app.register_blueprint(areas_blueprint)
    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)