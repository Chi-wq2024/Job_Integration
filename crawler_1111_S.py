import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

def safe_request(url, headers, max_retry=5):
    retry = 0
    while retry < max_retry:
        try:
            res = requests.get(url, headers=headers, timeout=10)
            if res.status_code == 200:
                return res
            else:
                print(f"⚠ HTTP 狀態 {res.status_code}，等待 5 秒後重試...")
                time.sleep(5)
                retry += 1
        except Exception as e:
            print(f"⚠ 連線錯誤：{e}")
            print("   等待 5 秒後重試…")
            time.sleep(5)
            retry += 1
    
    print(f"❌ 無法取得 {url} ，跳過此頁")
    return None


def scrape_1111_all_pages():

    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"
    }

    base_url = "https://www.1111.com.tw/search/job?page=1&col=ab&sort=desc&c0=100900%2C101100%2C101200%2C101300%2C101400%2C101500%2C101600%2C101800%2C102000"
    all_jobs = []
    page = 1

    while page<=150:

        print(f"正在爬第 {page} 頁...")

        url = base_url.format(page)
        res = safe_request(url, headers)
        if res is None:
            page += 1
            continue

        # 若被擋，重試
        if res.status_code != 200:
            print("⚠ 請求被拒，5 秒後重試...")
            time.sleep(5)
            continue

        soup = BeautifulSoup(res.text, "html.parser")
        job_listings = soup.find_all("div", class_="job-card__content")

        # 若找不到任何工作，結束
        if not job_listings:
            print("🎉 已到最後一頁，爬蟲結束！")
            break

        for job in job_listings:

            try:
                job_ele = job.find('a', {"class": "line-clamp-1"})
                job_name = job_ele.find("h2", {"class": "text-[18px]"}).text if job_ele else None
                job_link = f"https://www.1111.com.tw{job_ele['href']}" if job_ele else None

                company_and_category = job.find("a", {"class": "leading-[1.6]"})
                company = company_and_category.h2.text if company_and_category else ""
                category = company_and_category.h3.text if company_and_category else ""

                job_tags = job.find_all("div", class_="tag")
                job_tags_text = [tag.find("div", class_="pt-1").text for tag in job_tags]

                content_ele = job.find("p", class_="text-base")
                job_content = content_ele.text.strip() if content_ele else ""

                # 條件資料
                condition_item = job.find_all("div", class_="job-card-condition__item")
                location, salary, education, experience = ("", "", "", "")

                if len(condition_item) == 4:
                    location = condition_item[0].find("h4").text
                    salary = condition_item[1].find("h4").text if condition_item[1].find("h4") else "面議"
                    education = condition_item[2].find("h4").text if condition_item[2].find("h4") else "學歷不拘"
                    experience = condition_item[3].find("h4").text if condition_item[3].find("h4") else "經驗不拘"

                # 應徵人數
                newest_info = job.find("div", class_="job-summary")
                applyer_count = newest_info.text.split("｜")[1] if newest_info else ""

                # 加入總表
                all_jobs.append({
                    "title": job_name,
                    "job_link": job_link,
                    "company": company,
                    "category": category,
                    "tags": job_tags_text,
                    "content": job_content,
                    "location": location,
                    "salary": salary,
                    "education": education,
                    "experience": experience,
                    "applyer_count": applyer_count
                })

            except Exception as e:
                print("解析錯誤：", e)
                continue

        # 爬下一頁
        page += 1
        time.sleep(1)

    # 全部結束後存成 Excel
    df = pd.DataFrame(all_jobs)
    df.to_excel("1111_all_jobs_S.xlsx", index=False)
    print("📁 已成功輸出成 1111_all_jobs_S.xlsx")


if __name__ == "__main__":
    scrape_1111_all_pages()