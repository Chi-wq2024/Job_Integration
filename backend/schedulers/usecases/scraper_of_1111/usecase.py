from bs4 import BeautifulSoup
import requests

from backend.db.models.jobs import Job
from backend.schedulers.usecases.scraper_of_1111.result import ScraperResultSchema


class Scraper1111Usecase:

    @staticmethod
    def _mapping_area()->dict:
        """
        因 1111 人力銀行搜尋地區時，query_string 是用代號代替地區，
        因此我們想要根據地區搜尋對應的工作時，會需要江地區名稱轉換成爬取時網站可以辨識的編號
        """
        mapping = {
            # 台灣
            "台北市": {"contient": "Asia", "country": "台灣", "city": "台北市", "code": "100100"},
            "新北市": {"contient": "Asia", "country": "台灣", "city": "新北市", "code": "100200"},
            "基隆市": {"contient": "Asia", "country": "台灣", "city": "基隆市", "code": "100300"},
            "桃園市": {"contient": "Asia", "country": "台灣", "city": "桃園市", "code": "100500"},
            "新竹市": {"contient": "Asia", "country": "台灣", "city": "新竹市", "code": "100600"},
            "新竹縣": {"contient": "Asia", "country": "台灣", "city": "新竹縣", "code": "100700"},
            "苗栗縣": {"contient": "Asia", "country": "台灣", "city": "苗栗縣", "code": "100800"},
            "台中市": {"contient": "Asia", "country": "台灣", "city": "台中市", "code": "100900"},
            "南投縣": {"contient": "Asia", "country": "台灣", "city": "南投縣", "code": "101100"},
            "彰化縣": {"contient": "Asia", "country": "台灣", "city": "彰化縣", "code": "101200"},
            "雲林縣": {"contient": "Asia", "country": "台灣", "city": "雲林縣", "code": "101300"},
            "嘉義市": {"contient": "Asia", "country": "台灣", "city": "嘉義市", "code": "101400"},
            "嘉義縣": {"contient": "Asia", "country": "台灣", "city": "嘉義縣", "code": "101500"},
            "台南市": {"contient": "Asia", "country": "台灣", "city": "台南市", "code": "101600"},
            "高雄市": {"contient": "Asia", "country": "台灣", "city": "高雄市", "code": "101800"},
            "屏東縣": {"contient": "Asia", "country": "台灣", "city": "屏東縣", "code": "102000"},
            "宜蘭縣": {"contient": "Asia", "country": "台灣", "city": "宜蘭縣", "code": "100400"},
            "花蓮縣": {"contient": "Asia", "country": "台灣", "city": "花蓮縣", "code": "102100"},
            "台東縣": {"contient": "Asia", "country": "台灣", "city": "台東縣", "code": "102200"},
            "澎湖縣": {"contient": "Asia", "country": "台灣", "city": "澎湖縣", "code": "102300"},
            "金門縣": {"contient": "Asia", "country": "台灣", "city": "金門縣", "code": "102400"},
            "連江縣": {"contient": "Asia", "country": "台灣", "city": "連江縣", "code": "102500"},

            # 國際
            "北美洲": {"contient": "North America", "code": "130100,130200"},
            "中南美洲": {"contient": "South America", "code": "130300"},
            "歐洲": {"contient": "Europe", "code": "140100,140200,140300,140400,140500"},
            "日本": {"contient": "Asia", "country": "日本", "code": "120101"},
            "韓國": {"contient": "Asia", "country": "韓國", "code": "120102"},
        }

        return mapping

    @staticmethod
    def _scraping(state_code: str, page: int=1)->BeautifulSoup:
        url = f"https://www.1111.com.tw/search/job?page={page}&col=ab&sort=desc&co={state_code}"
        response = requests.get(url)
        soup = BeautifulSoup(response.text, 'html.parser')
        
        return soup
    
    @staticmethod
    def _format_job_info(job: str):
        job_ele = job.find('a', {"class": "line-clamp-1"})
        job_link = f"https://www.1111.com.tw{job_ele['href']}" if job_ele else None
        job_name = job_ele.find("h2", {"class": "text-[18px]"}).text

        company_and_category = job.find("a", {"class": "leading-[1.6]"})
        company = company_and_category.h2.text

        job_content = job.find("p", class_="text-base").text.replace("\n", "").strip()

        [location_ele, salary_ele, education_ele, experience_ele] = job.find_all("div", class_="job-card-condition__item")
        location = location_ele.find("h4", class_="job-card-condition__text").text
        salary = salary_ele.find("h4", class_="job-card-condition__text").text if salary_ele.find("h4", class_="job-card-condition__text") else "面議"
        education = education_ele.find("h4", class_="job-card-condition__text").text if education_ele.find("h4", class_="job-card-condition__text") else "學歷不拘"
        experience = experience_ele.find("h4", class_="job-card-condition__text").text if experience_ele.find("h4", class_="job-card-condition__text") else "經驗不拘"
        
        newest_info = job.find("div", class_="job-summary").text
        applyer_count = newest_info.split("｜")[1]

        schema = ScraperResultSchema()
        job_info = schema.load({
            "title": job_name,
            "job_link": job_link,
            "company": company,
            "content": job_content,
            "address": location,
            "salary": salary,
            "edu_condition": education,
            "exp_condition": experience,
            "applyer_count": applyer_count
        })

        return job_info
    
    def execute(self):

        # 1. 取得所有地區
        all_states = self._mapping_area()

        # 2. 遞迴每個地區，向人力銀行獲取該地區職缺資訊
        for name, info in all_states.items():
            current_page = 1
            website_content = Scraper1111Usecase._scraping(state_code=info.get("code"), page=current_page)

            # 3. 獲取該頁面的職缺資訊並進行資訊整理
            job_listings = website_content.find_all('div', class_='job-card__content')

            jobs = []
            for job in job_listings:
                job_info = Scraper1111Usecase._format_job_info(job=job)
                if job_info in jobs:
                    is_final_page = True
                    break

                jobs.append(job_info)

                current_page += 1
                website_content = Scraper1111Usecase._scraping(state_code=info.get("code"), page=current_page)

        # 4. 將整理好的職缺紀錄更新或新增到資料庫中
        Job.insert_on_conflict_do_update(jobs=jobs)

        # 5. 將人力銀行中已不存在的職缺進行軟刪除
        Job.delete_missing_jobs(jobs=jobs)
        