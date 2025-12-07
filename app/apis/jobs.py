# /app/api/jobs.py

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List
from app import schemas 
from app import crud 
from app.db.connector import get_db 
# 從 schemas 匯入 JobResponse (假設您已修正 schemas.py)
from app.schemas import JobResponse 

# 🚨 1. 定義 APIRouter 實例，設定 prefix="/jobs" 🚨
router = APIRouter(
    prefix="/jobs",  # 這裡只設置 /jobs 前綴
    tags=["Jobs"]
)

# 2. 縣市搜尋路由 (地圖點擊功能)
@router.get("/city/{city_or_address}", response_model=List[JobResponse])
def get_jobs_by_city_api(
    city_or_address: str, 
    db: Session = Depends(get_db)
):
    # 確保 crud.get_jobs_by_city 函式存在
    jobs = crud.get_jobs_by_city(db, city_or_address=city_or_address)
    return jobs 

# 3. 關鍵字搜尋路由 (搜尋欄位功能)
@router.get(
    "/search", # 完整路徑將是： /api + /jobs + /search = /api/jobs/search
    response_model=List[JobResponse], 
    summary="根據關鍵字搜尋職缺"
)
def search_jobs_api(
    keyword: str = Query(..., description="搜尋關鍵字，例如: 資料工程師"),
    db: Session = Depends(get_db)
):
    """
    根據使用者輸入的關鍵字，在職缺名稱和公司名稱中進行模糊匹配搜尋。
    """
    # 確保 crud.search_jobs 函式存在
    return crud.search_jobs(db, keyword)