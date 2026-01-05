import requests

from db.models.jobs import Job, JobOrigin
from schedulers.usecases.scraper_of_104.result import ScraperParameter

class Scraper104Usecase:

    @staticmethod
    def _scraping(page: int = 1, pagesize: int = 20):
        url = f"https://www.104.com.tw/jobs/search/api/jobs?page={page}&pagesize={pagesize}"
        headers = {
            "User-Agent": "Mozilla/5.0",
            "Referer": "https://www.104.com.tw/jobs/search/"
        }
        return requests.get(url,headers=headers).json()

    def _valid_and_add_job_info_to_list(self, job: dict):

        result = ScraperParameter.parse_result(job)
        return result

    def execute(self):
        """執行 104人力銀行 爬蟲邏輯"""
        # 1. 初始化分頁參數
        total_pages = 1
        current_page = 1
        jobs = []

        # 2. 遞迴獲取人力銀行的所有職缺，將這些職缺進行資料整理並放入 jobs 清單中
        while current_page <= total_pages:
            print(f"current_page: {current_page}")

            page_response = Scraper104Usecase._scraping(page=current_page, pagesize=20)
            total_pages = page_response["metadata"].get("pagination", {}).get("lastPage", 1)

            joblist = page_response["data"]
            for job in joblist:
                job_info = self._valid_and_add_job_info_to_list(job)
                if job_info:
                    jobs.append(job_info)
            
            current_page += 1
            
        # 3. 將整理好的職缺紀錄更新或新增到資料庫中
        Job.insert_on_conflict_do_update(jobs=jobs)

        # 4. 將人力銀行中已不存在的職缺進行軟刪除
        Job.delete_missing_jobs(jobs=jobs, origin=JobOrigin.ONEOFOUR.value)