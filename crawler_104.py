import requests
import pandas as pd
import time

keyword = "資料工程師"
all_jobs = []

headers = {
    "User-Agent": "Mozilla/5.0",
    "Referer": "https://www.104.com.tw/jobs/search/"
}

# 先抓第一頁，取得總筆數和每頁筆數
url = f"https://www.104.com.tw/jobs/search/list?keyword={keyword}&page=1"
res = requests.get(url, headers=headers)
data = res.json()

total_jobs = data["data"]["totalCount"]
jobs_per_page = len(data["data"]["list"])
total_pages = (total_jobs // jobs_per_page) + 1
print(f"總共有 {total_jobs} 筆職缺，約 {total_pages} 頁")

# 爬每一頁
for page in range(1, total_pages + 1):
    url = f"https://www.104.com.tw/jobs/search/list?keyword={keyword}&page={page}"
    res = requests.get(url, headers=headers)
    data = res.json()
    
    for job in data["data"]["list"]:
        job_info = {
            "職缺名稱": job["jobName"],
            "公司名稱": job["custName"],
            "地點": job["jobAddrNoDesc"],
            "薪資": job["salaryDesc"],
            "網址": f'https://www.104.com.tw/job/{job["jobNo"]}',
        }
        all_jobs.append(job_info)
    
    time.sleep(1)  # 暫停 1 秒，避免被封鎖
    print(f"已完成第 {page} 頁")

# 存成 Excel
df = pd.DataFrame(all_jobs)
df.to_excel("104_jobs_all_pages.xlsx", index=False)
print("爬蟲完成，已存 Excel！")
