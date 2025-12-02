# crud.py

from sqlalchemy.orm import Session
# 假設您已正確匯入 Job 和 Area 模型
from app.db.models.jobs import Job
from app.db.models.areas import Area 
from typing import List

def get_jobs_by_city(db: Session, city_or_address: str) -> List[Job]:
    """
    根據縣市名稱，查詢該地區所有職缺資料。
    """
    # 1. 查詢 Area 表，找到對應的地區物件
    area = db.query(Area).filter(Area.city == city_or_address).first()
    
    if not area:
        # 如果地區不存在 (理論上不會發生，因為您已成功映射)
        print(f"DEBUG: 地區 {city_or_address} 在 Area Table 中找不到。")
        return []

    # 🚨【檢查點一】：確認 Area ID 是否正確
    print(f"DEBUG: 找到地區 ID: {area.id}，名稱: {area.city}") 

    # 2. 接著使用 area.id (area_id) 查詢 jobs 表
    # 🚨【檢查點二】：確保 Job 模型中的外來鍵欄位名稱是 area_id (或您實際使用的名稱)
    jobs = db.query(Job).filter(Job.area_id == area.id).all() 
    
    # 🚨【檢查點三】：確認查詢結果
    print(f"DEBUG: 查詢到職缺數量: {len(jobs)}")
    
    return jobs