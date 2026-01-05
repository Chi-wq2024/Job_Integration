from pydoc import text
from typing import List
from flask import Blueprint, request

from db.connector import db
from db.models.members import Member

areas_blueprint = Blueprint("areas", __name__)
jobs_blueprint = Blueprint("jobs", __name__)
members_blueprint = Blueprint("members", __name__)
admin_blueprint = Blueprint("admin", __name__)
auth_blueprint = Blueprint("auth", __name__)

@areas_blueprint.post("/api/areas")
def create_area():
    from apis.controllers import create_area_controller

    query = request.get_json()
    result = create_area_controller(query)
    return result

@jobs_blueprint.get("/api/jobs")
def get_jobs():
    """
    這個路徑處理兩種情況:
    情況一: 載入首頁時，不分地區將所有工作都渲染出來
    情況二: 使用者在搜尋欄中輸入關鍵字後，會從資料取出帶有這些關鍵字的資料(不分地區)
    """
    from apis.controllers import get_jobs_in_area
    from apis.controllers import get_jobs_with_keyword

    query = request.args.to_dict()
    raw_token = request.headers.get("Authorization")
    query.update({"token": raw_token})

    if "search" in query.keys():
        result = get_jobs_with_keyword(query)
    else:
        result = get_jobs_in_area(query)
        
    return result

@jobs_blueprint.get("/api/jobs/<city>")
def get_jobs_in_city(city):
    """當使用者點擊特定區域時，會找到資料庫中該區域的職缺"""
    from apis.controllers import get_jobs_in_area
    raw_token = request.headers.get("Authorization")
    query = {"token": raw_token, "city": city}
    result = get_jobs_in_area(query)
    return result

@jobs_blueprint.post("/api/jobs")
def add_job_as_user_favorite_route():
    """使用者將職缺加入收藏"""
    raw_token = request.headers.get("Authorization")
    query = request.get_json()
    query.update({"token": raw_token})

    from apis.controllers import add_job_as_user_favorite
    result = add_job_as_user_favorite(query)
    return result


# 範例路由：顯示所有會員列表
@members_blueprint.get("/api/members")
def get_members():
    """獲取會員列表"""
    from apis.controllers import get_members
    result = get_members()
    return result

@members_blueprint.get("/api/members/<int:member_id>/jobs")
def get_member_favorite_jobs_route(member_id: int):
    from apis.controllers import get_member_favorite_jobs
    result = get_member_favorite_jobs(member_id)
    return result

# 新增 SQL 查詢執行路由
@admin_blueprint.post("/api/query")
def execute_sql_query():
    from apis.controllers import execute_sql_command
    query = request.get_json()
    result = execute_sql_command(query)
    return result

# 登入路徑
@auth_blueprint.post("/api/login")
def login_route():
    from apis.controllers import login
    query = request.get_json()
    result = login(query)
    return result

# 註冊路徑
@auth_blueprint.post("/api/register")
def register_route():
    from apis.controllers import register
    query = request.get_json()
    result = register(query)
    return result

# 獲取使用者資訊路徑
@auth_blueprint.get("/api/user")
def get_user_info_route():
    from apis.controllers import get_user_info
    token = request.headers.get("Authorization")
    result = get_user_info(token)
    return result