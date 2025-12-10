# schemas.py

from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

# 1. 輸出格式：職缺詳細資訊
class JobResponse(BaseModel):
    id: int
    title: str
    company: str
    job_link: str
    content: str
    address: str
    salary: str
    edu_condition: str
    exp_condition: str
    applyer_count: int
    # 確保回傳縣市名稱

    class Config:
        # 讓 Pydantic 能夠將 SQLAlchemy 物件自動轉換為 Pydantic 格式
        orm_mode = True 

# 2. 輸出格式：縣市職缺總數 (供地圖視覺化使用)
class CityJobCount(BaseModel):
    city_name: str
    job_count: int