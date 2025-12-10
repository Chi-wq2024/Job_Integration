from flask import Blueprint, request

areas_blueprint = Blueprint("areas", __name__)
jobs_blueprint = Blueprint("jobs", __name__)

@areas_blueprint.post("/areas")
def create_area():
    from backend.apis.controllers import create_area_controller

    query = request.get_json()
    result = create_area_controller(query)
    return result

@jobs_blueprint.get("/jobs")
def get_jobs():
    from backend.apis.controllers import get_jobs_in_area

    result = None
    return result

@jobs_blueprint.get("/jobs/<city>")
def get_jobs_in_city(city):
    from backend.apis.controllers import get_jobs_in_area

    query = {"city": city}
    result = get_jobs_in_area(query)
    return result