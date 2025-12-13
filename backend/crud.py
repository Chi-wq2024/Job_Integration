# crud.py

from sqlalchemy.orm import Session
# 假設您已正確匯入 Job 和 Area 模型
from backend.db.models.jobs import Job
from backend.db.models.areas import Area 
from typing import List

def get_jobs_by_city(db: Session, city_or_address: str) -> List[Job]:
    """
    根據縣市名稱，查詢該地區所有職缺資料。
    """
    # 1. 查詢 Area 表，找到對應的地區物件
    area = db.query(Area).filter(Area.city == city_or_address).first()
    
    if not area:
        # 如果地區不存在 (理論上不會發生，因為已成功映射)
        print(f"DEBUG: 地區 {city_or_address} 在 Area Table 中找不到。")
        return []

    # 確認 Area ID 是否正確
    print(f"DEBUG: 找到地區 ID: {area.id}，名稱: {area.city}") 

    # 2. 接著使用 area.id (area_id) 查詢 jobs 表
    # 確保 Job 模型中的外來鍵欄位名稱是 area_id (或您實際使用的名稱)
    jobs = db.query(Job).filter(Job.area_id == area.id).all() 
    
    # 確認查詢結果
    print(f"DEBUG: 查詢到職缺數量: {len(jobs)}")
    
    return jobs


def search_jobs(db: Session, keyword: str):
    """
    根據關鍵字搜尋職缺標題 (title) 或公司名稱 (company_name)。
    """
    if not keyword:
        return []

    # 使用 LIKE 進行模糊匹配，並使用 or_ 允許在多個欄位中搜尋
    search_pattern = f"%{keyword}%"
    
    jobs = db.query(Job).filter(
        or_(
            Job.title.ilike(search_pattern),  # 職缺名稱欄位為 title
            Job.company.ilike(search_pattern) # 公司名稱欄位為 company
        )
    ).limit(100).all() # 限制返回筆數，避免過度查詢

    return jobs


def search_jobs(db: Session, keyword: str):
    """
    根據關鍵字搜尋職缺標題 (title) 或公司名稱 (company_name)。
    """
    if not keyword:
        return []

    # 使用 LIKE 進行模糊匹配，並使用 or_ 允許在多個欄位中搜尋
    search_pattern = f"%{keyword}%"
    
    jobs = db.query(Job).filter(
        or_(
            Job.title.ilike(search_pattern),  # 職缺名稱欄位為 title
            Job.company.ilike(search_pattern) # 公司名稱欄位為 company
        )
    ).limit(100).all() # 限制返回筆數，避免過度查詢

    return jobs