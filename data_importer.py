import os
import glob
import pandas as pd
from sqlalchemy.orm import Session
from sqlalchemy import create_engine
from typing import List, Dict, Any

# ⚠️ 替換成您的實際路徑和模型！
# --- 假設這是您的資料庫連線工廠 ---
# 您可能需要修改這裡來匹配您的專案結構
from backend.db.connector import db 
from backend.db.models.areas import Area 
from backend.db.models.jobs import Job

# --- 爬蟲產生的檔案列表 ---
# 假設所有 Excel 檔案都在當前目錄
EXCEL_FILES_PATTERN = '*_jobs.xlsx'
FILE_DIRECTORY = '.' # 或 '/data/jobs/' 等實際路徑

def get_db_session() -> Session:
    """獲取資料庫 Session (類似於 FastAPI 的 get_db)"""
    db_session = db.session_factory()
    try:
        yield db_session
    finally:
        db_session.close()

def get_area_id_mapping(db: Session) -> Dict[str, int]:
    """
    從 Area Table 中讀取所有地區名稱和 ID，建立對應字典
    例如: {'台北市': 3, '新北市': 5, ...}
    """
    print("正在建立地區名稱到 ID 的映射...")
    # 查詢所有有 city 欄位的地區
    areas = db.query(Area.city, Area.id).filter(Area.city.isnot(None)).all()
    
    # 建立字典
    area_map = {city: id for city, id in areas}
    print(f"成功映射 {len(area_map)} 個地區。")
    return area_map

def import_jobs_from_excel():
    """主函數：讀取 Excel、處理、寫入資料庫"""
    
    # 獲取資料庫 Session
    session = next(get_db_session()) 
    area_id_map = get_area_id_mapping(session)
    
    all_job_data: List[Dict[str, Any]] = []
    
    # 1. 遍歷所有 Excel 檔案
    for file_path in glob.glob(os.path.join(FILE_DIRECTORY, EXCEL_FILES_PATTERN)):
        file_name = os.path.basename(file_path)
        
        # 提取縣市名稱，例如從 "臺北市_jobs.xlsx" 提取 "臺北市"
        city_name = file_name.replace('_jobs.xlsx', '')
        
        if city_name not in area_id_map:
            print(f"⚠️ 警告: 檔案名稱 {city_name} 在 Area Table 中找不到對應 ID，跳過。")
            continue

        area_id = area_id_map[city_name]
        
        try:
            # 讀取 Excel 檔案
            df = pd.read_excel(file_path)
            
            # 2. 資料清理與轉換
            for index, row in df.iterrows():
                # 將 Pandas Row 轉換為 Python 字典
                job_dict = row.to_dict()
                
                # 🚨【關鍵步驟】: 加入 area_id 關聯
                job_dict['area_id'] = area_id 
                
                # 由於 Excel 中可能沒有所有資料庫欄位，這裡只保留需要的欄位
                # 請根據您的 Job 模型欄位進行調整
                job_data = {
                    'title': job_dict.get('title'),
                    'job_link': job_dict.get('job_link'),
                    'company': job_dict.get('company'),
                    'content': job_dict.get('content'),
                    'address': job_dict.get('address'),
                    'salary': job_dict.get('salary'),
                    'edu_condition': job_dict.get('edu_condition'),
                    'exp_condition': job_dict.get('exp_condition'),
                    'applyer_count': job_dict.get('applyer_count'),
                    'area_id': job_dict.get('area_id'), # 已經關聯
                    # 其他欄位...
                }
                
                all_job_data.append(job_data)
                
            print(f"✅ 成功讀取 {city_name} 的 {len(df)} 筆資料。")

        except Exception as e:
            print(f"❌ 讀取檔案 {file_name} 時發生錯誤: {e}")


    # 3. 執行批次寫入資料庫
    if all_job_data:
        print(f"\n--- 準備批次寫入 {len(all_job_data)} 筆職缺資料 ---")
        
        # 🚨【關鍵修正】: 使用 Pandas 進行去重
        df_all = pd.DataFrame(all_job_data)
        
        # 假設 'job_link' 是唯一的鍵，移除重複的連結，只保留第一個出現的
        df_unique = df_all.drop_duplicates(subset=['job_link'], keep='first')
        
        all_job_data_unique = df_unique.to_dict('records')
        
        print(f"✅ 去重後，準備寫入 {len(all_job_data_unique)} 筆【唯一】職缺資料。")
        
        # 將所有字典轉換成 Job 模型的實例
        job_objects = [Job(**data) for data in all_job_data_unique]
        
        # 批量加入 session
        session.add_all(job_objects)
        
        # 提交到資料庫
        session.commit()
        print("🎉 批次寫入資料庫成功！")

    session.close()


if __name__ == '__main__':
    # 建議先執行 SQL TRUNCATE 或 Python 刪除函數，確保資料庫是空的
    # clear_all_jobs(next(get_db_session())) # 如果您有這個函數，可以解除註解
    
    import_jobs_from_excel()