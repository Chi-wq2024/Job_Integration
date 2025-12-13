from pydoc import text
from typing import List
from flask import Blueprint, request

from backend.db.connector import db
from backend.db.models.members import Member

areas_blueprint = Blueprint("areas", __name__)
jobs_blueprint = Blueprint("jobs", __name__)
members_blueprint = Blueprint("members", __name__)
admin_blueprint = Blueprint("admin", __name__)

@areas_blueprint.post("/areas")
def create_area():
    from backend.apis.controllers import create_area_controller

    query = request.get_json()
    result = create_area_controller(query)
    return result

@jobs_blueprint.get("/jobs")
def get_jobs():
    """
    這個路徑處理兩種情況:
    情況一: 載入首頁時，不分地區將所有工作都渲染出來
    情況二: 使用者在搜尋欄中輸入關鍵字後，會從資料取出帶有這些關鍵字的資料(不分地區)
    """
    from backend.apis.controllers import get_jobs_in_area
    from backend.apis.controllers import get_jobs_with_keyword

    query = request.args.to_dict()

    if "search" in query.keys():
        result = get_jobs_with_keyword(query)
    else:
        result = get_jobs_in_area(query)
    return result

@jobs_blueprint.get("/jobs/<city>")
def get_jobs_in_city(city):
    """當使用者點擊特定區域時，會找到資料庫中該區域的職缺"""
    from backend.apis.controllers import get_jobs_in_area

    query = {"city": city}
    result = get_jobs_in_area(query)
    return result

# 範例路由：顯示所有會員列表
@members_blueprint.get("/members")
def get_members():
    """獲取會員列表"""
    from backend.apis.controllers import get_members
    result = get_members()
    return result

# 新增 SQL 查詢執行路由
@admin_blueprint.post("/query")
def execute_sql_query():
    from backend.apis.controllers import execute_sql_command
    query = request.get_json()
    print(query)
    result = execute_sql_command(query)
    return result