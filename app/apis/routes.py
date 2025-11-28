from flask import Blueprint, request

areas_blueprint = Blueprint('areas', __name__)

@areas_blueprint.post("/areas")
def create_area():
    from app.apis.controllers import create_area_controller

    query = request.get_json()
    result = create_area_controller(query)
    return result