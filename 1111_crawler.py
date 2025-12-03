import pandas as pd
import random
import time
import requests
from bs4 import BeautifulSoup
from typing import Dict, Any, List
import re

def clean_excel_string(text: str) -> str:
    """清理 Excel 不允許的控制字元、多餘空白和換行符"""
    if not isinstance(text, str):
        return text # 非字串直接返回
    
    # 1. 移除所有 XML 不允許的控制字元 (如 \x0b, \x0c 等)
    # [^] 表示匹配任何字元，包括換行符
    cleaned_text = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]', '', text)
    
    # 2. 將所有多餘的換行符和 Tab 替換成單一空格
    cleaned_text = cleaned_text.replace('\n', ' ').replace('\t', ' ').replace('\r', ' ')
    
    # 3. 移除多餘的連續空格
    cleaned_text = re.sub(r'\s+', ' ', cleaned_text).strip()
    
    return cleaned_text

# --- 1. 地區代碼映射 ---
def get_area_mapping() -> Dict[str, Dict[str, str]]:
    """
    獲取 1111 人力銀行地區代碼與名稱的映射。
    """
    mapping = {
        # 台灣 (假設 area_id 是根據您的 areas 資料表定義的整數)
        # 這裡我們只使用地區名稱和代碼
        "台北市": {"code": "100100"},
        "新北市": {"code": "100200"},
        "基隆市": {"code": "100300"},
        "桃園市": {"code": "100500"},
        "新竹市": {"code": "100600"},
        "新竹縣": {"code": "100700"},
        "苗栗縣": {"code": "100800"},
        "台中市": {"code": "100900"},
        "南投縣": {"code": "101100"},
        "彰化縣": {"code": "101200"},
        "雲林縣": {"code": "101300"},
        "嘉義市": {"code": "101400"},
        "嘉義縣": {"code": "101500"},
        "台南市": {"code": "101600"},
        "高雄市": {"code": "101800"},
        "屏東縣": {"code": "102000"},
        "宜蘭縣": {"code": "100400"},
        "花蓮縣": {"code": "102100"},
        "台東縣": {"code": "102200"},
        "澎湖縣": {"code": "102300"},
        "金門縣": {"code": "102400"},
        "連江縣": {"code": "102500"},

        # 國際 (單純示範，如果不需要可以刪除)
        "北美洲": {"code": "130100,130200"},
        "歐洲": {"code": "140100,140200,140300,140400,140500"},
        "日本": {"code": "120101"},
        "韓國": {"code": "120102"},
    }
    return mapping


# --- 2. 網頁解析與請求 ---
def parse_response(page: int, state_code: str) -> BeautifulSoup:
    """
    發送請求並解析網頁內容。
    """
    url = f"https://www.1111.com.tw/search/job?page={page}&col=ab&sort=desc&co={state_code}"
    # 增加 User-Agent 避免被網站阻擋
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, 'html.parser')
    return soup


# --- 3. 核心爬蟲與儲存邏輯 ---
def scraping_and_analysis_web(state_name: str, state_code: str):
    """
    針對特定地區代碼，執行分頁爬取並將結果儲存為獨立檔案。
    """
    page = 1
    jobs: List[Dict[str, Any]] = []
    is_final_page = False
    
    print(f"--- 開始爬取地區: {state_name} (代碼: {state_code}) ---")
    
    while not is_final_page and page < 50: # 限制最大頁數以防無限循環
        try:
            website_content = parse_response(page, state_code)
            job_listings = website_content.find_all('div', class_='job-card__content')
            
            if not job_listings:
                is_final_page = True
                break

            for job in job_listings:
                job_ele = job.find('a', {"class": "line-clamp-1"})
                
                # 提取基本資訊
                job_link = f"https://www.1111.com.tw{job_ele['href']}" if job_ele else None
                job_name = job_ele.find("h2", {"class": "text-[18px]"}).text.strip()
                company = job.find("a", {"class": "leading-[1.6]"}).h2.text.strip()
                
                # 🚨【關鍵修正】: 使用新的清理函數處理 job_content
                job_content_raw = job.find("p", class_="text-base").text
                job_content = clean_excel_string(job_content_raw)

                # 提取條件資訊 (注意：這裡與您的資料庫欄位命名進行匹配)
                [location_ele, salary_ele, education_ele, experience_ele] = job.find_all("div", class_="job-card-condition__item")
                location = location_ele.find("h4", class_="job-card-condition__text").text.strip()
                salary = salary_ele.find("h4", class_="job-card-condition__text").text.strip() if salary_ele.find("h4", class_="job-card-condition__text") else "面議"
                education = education_ele.find("h4", class_="job-card-condition__text").text.strip() if education_ele.find("h4", class_="job-card-condition__text") else "學歷不拘"
                experience = experience_ele.find("h4", class_="job-card-condition__text").text.strip() if experience_ele.find("h4", class_="job-card-condition__text") else "經驗不拘"
                
                # 提取應徵人數
                newest_info = job.find("div", class_="job-summary").text
                applyer_count_str = newest_info.split("｜")[1].strip().replace('人應徵', '').replace(',', '')
                
                # 檢查重複，防止無限循環 (這裡只檢查 job_link 即可，比檢查整個 dict 更快)
                # if job_link in [j['job_link'] for j in jobs]:
                #     is_final_page = True
                #     break

                new_job_data = {
                    "title": clean_excel_string(job_name),
                    "job_link": job_link,
                    "company": clean_excel_string(company),
                    "content": job_content,
                    "address": location, # <--- 修正為 'address' 來匹配資料庫
                    "salary": salary,
                    "edu_condition": education,
                    "exp_condition": experience,
                    "applyer_count": int(applyer_count_str) if applyer_count_str.isdigit() else 0,
                    "area_id": 0 # <--- 這裡暫時設為 0，等待後續的匯入腳本進行映射
                }
                jobs.append(new_job_data)
            
            page += 1
            
            sleep_time = random.uniform(3, 6)
            print(f"休息 {sleep_time:.2f} 秒，準備爬取第 {page} 頁...")
            time.sleep(sleep_time)
            
        except Exception as e:
            print(f"爬取 {state_name} 第 {page} 頁時發生錯誤: {e}")
            break # 遇到錯誤即停止該地區爬取

    # --- 資料儲存 ---
    if jobs:
        df = pd.DataFrame(jobs)
        
        # 🚨【關鍵修正】: 在寫入前，強制篩選 address 欄位包含當前地區名稱的資料
        # 注意：我們使用 str.contains 模糊匹配，因為 address 欄位可能包含街道資訊
        
        df_filtered = df[df['address'].str.contains(state_name, na=False)]
        
        # 檢查是否有過濾後的資料
        if not df_filtered.empty:
            file_name = f"{state_name}_jobs.xlsx"
            df_filtered.to_excel(file_name, index=False)
            print(f"✅ 成功儲存 {state_name} 的 {len(df_filtered)} 筆【精準匹配】職缺到 {file_name}")
        else:
            print(f"❌ 地區 {state_name} 經過本地過濾後，沒有找到精準匹配職缺。")
    else:
        print(f"❌ 地區 {state_name} 沒有抓取到有效職缺。")


# --- 4. 主執行邏輯 ---
if __name__ == "__main__":
    all_states = get_area_mapping()
    for state_name, info in all_states.items():
        state_code = info["code"]
        # 傳入地區名稱 (state_name) 和代碼 (state_code)
        scraping_and_analysis_web(state_name=state_name, state_code=state_code)
        
        region_sleep_time = random.uniform(10, 20)
        print(f"\n--- 爬完 {state_name}。休息 {region_sleep_time:.2f} 秒，準備下一個地區。---\n")
        time.sleep(region_sleep_time)

    print("\n\n=== 所有地區爬取任務完成！ ===\n")