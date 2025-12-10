# /app/api/admin.py

from fastapi import APIRouter, Depends, Request
from fastapi.templating import Jinja2Templates
from sqlalchemy import text
from sqlalchemy.orm import Session
from app.db.connector import get_db
from app.db.models.members import Member # 會員模型
from app.db.models.jobs import Job       # 職缺模型
from typing import List

# 設置模板目錄
TEMPLATE_DIR = "/Users/wanci/Desktop/Job_Integration/app/templates" # 確保這裡和上面完全一樣
templates = Jinja2Templates(directory=TEMPLATE_DIR)

router = APIRouter(
    prefix="/admin",
    tags=["Admin"]
)

# 範例路由：顯示所有會員列表
@router.get("/", name="admin_dashboard")
def admin_dashboard(
    request: Request, 
    db: Session = Depends(get_db)
):
    # 1. 執行查詢：獲取所有會員資料
    members: List[Member] = db.query(Member).all()
    
    # 2. 獲取系統總覽數據（例如總職缺數）
    total_jobs_count = db.query(Job).count()

    # 3. 渲染管理頁面 HTML 模板
    return templates.TemplateResponse(
        "admin_dashboard.html", # 渲染這個 HTML 文件
        {
            "request": request,
            "members": members,
            "total_jobs": total_jobs_count,
            "system_status": "Operational" # 簡單的狀態顯示
        }
    )

# 新增 SQL 查詢執行路由
@router.post("/query")
def execute_sql_query(
    request: Request, 
    query_data: dict, # 接收前端傳來的 JSON 數據
    db: Session = Depends(get_db)
):
    sql_query = query_data.get("sql_query", "")
    
    # ⚠️ 安全檢查：僅允許 SELECT 查詢 ⚠️
    # 這是為了防止老師或使用者輸入 DELETE, DROP, UPDATE 等危險操作。
    if not sql_query.lower().strip().startswith("select"):
        return {"error": "只允許執行 SELECT 查詢語句。"}, 400

    try:
        # 執行查詢
        # 使用 db.execute(text(sql_query)) 來執行原始 SQL
        result = db.execute(text(sql_query))
        
        # 獲取結果的欄位名稱 (headers)
        headers = list(result.keys())
        # 獲取所有行數據
        rows = [list(row) for row in result.fetchall()]
        
        return {
            "headers": headers,
            "rows": rows,
            "success": True
        }
        
    except Exception as e:
        # 處理 SQL 語法錯誤或資料庫錯誤
        db.rollback()
        return {"error": f"SQL 查詢執行失敗: {e}"}, 500