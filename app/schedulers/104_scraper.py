import requests
from bs4 import BeautifulSoup

def map_education_level(code: int) -> str:
    mapping = {
        0: "不拘",
        1: "國中",
        2: "高中職",
        3: "專科",
        4: "大學",
        5: "碩士",
        6: "博士",
    }
    return mapping.get(code, "不拘")

def scraping_and_analysis_web():
    url = "https://www.104.com.tw/jobs/search/api/jobs?page=1&pagesize=20"
    headers = {
        "User-Agent": "Mozilla/5.0",
        "Referer": "https://www.104.com.tw/jobs/search/"
    }
    response = requests.get(url,headers=headers).json()
    total_pages = response["metadata"].get("pagination", {}).get("lastPage", 1)
    joblist = response["data"]
    jobs = []

    for page in range(2, total_pages):
        url = f"https://www.104.com.tw/jobs/search/api/jobs?page={page}&pagesize=20"
        response = requests.get(url,headers=headers).json()
        joblist = response["data"]
        for job in joblist["list"]:
            company = job["custName"]
            job_description = job["descSnippet"].replace("\n", "")
            address = job["jobAddrNoDesc"]+job["jobAddress"]
            job_title = job["jobName"]
            job_link = job["link"].get("job")
            salary = f"{job["salaryLow"]}至{job["salaryHigh"]}"
            edu_condition = map_education_level(min(job["optionEdu"]))
            exp_condition = job["period"]
            applyer_count = job["applyCnt"]
            
            new_job_data = {
                "title": job_title,
                "job_link": job_link,
                "company": company,
                "content": job_description,
                "location": address,
                "salary": salary,
                "edu_condition": f"{edu_condition}以上" if edu_condition != "不拘" else "不拘",
                "exp_condition": f"{exp_condition}年以上" if exp_condition > 0 else "不拘",
                "applyer_count": applyer_count
            }
        
            jobs.append(new_job_data)

if __name__ == "__main__":
    scraping_and_analysis_web()