# main.py

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app import schemas 
from app import crud 
from app.db.connector import get_db 
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI # ⚠️ 確保這裡有導入 FastAPI

# 1. 定義路由 (Router)
router = APIRouter()

@router.get("/jobs/city/{city_or_address}", response_model=List[schemas.JobResponse])
def get_jobs_by_city_api(
    city_or_address: str, 
    db: Session = Depends(get_db)
):
    jobs = crud.get_jobs_by_city(db, city_or_address=city_or_address)
    return jobs 

# 2. 應用程式實例 (APP Instance)
app = FastAPI()

# 3. 註冊 CORS 中介軟體
origins = ["*", "http://127.0.0.1:8000", "http://localhost:8000"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,  
    allow_credentials=True,
    allow_methods=["*"],    
    allow_headers=["*"],    
)

# 🚨【關鍵修正】: 將路由註冊到應用程式實例中！
# 您的前端呼叫是 /api/jobs/city/{city}，所以前綴 prefix="/api"
app.include_router(router, prefix="/api", tags=["jobs"])