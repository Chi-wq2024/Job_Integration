# main.py

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from backend import schemas 
from backend import crud 
from backend.db.connector import get_db 
from fastapi.middleware.cors import CORSMiddleware
# 匯入定義了所有 /jobs 相關路由的 APIRouter 實例
from app.apis.jobs import router as jobs_router 
from app.apis.admin import router as admin_router # 引入新的管理員路由

# 應用程式實例
app = FastAPI(title="Job Integration API")

# 註冊 CORS 中介軟體
origins = ["*", "http://127.0.0.1:8000", "http://localhost:8000"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 引入 jobs_router，並設置正確的前綴 /api
# 完整路徑將是：/api + /jobs (來自 jobs_router 內部的 prefix)
# 如果您的前端呼叫 /api/jobs/search，這裡應該只需要 prefix="/api"
app.include_router(jobs_router, prefix="/api", tags=["jobs"])

# 新增 Admin 路由，這裡不使用 /api 前綴，直接用根目錄 /admin
app.include_router(admin_router)