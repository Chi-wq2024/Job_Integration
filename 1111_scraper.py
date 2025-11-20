import requests
from bs4 import BeautifulSoup

def scraping_and_analysis_web():
    url = "https://www.1111.com.tw/search/job?page=1&col=ab&sort=desc"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    job_listings = soup.find_all('div', class_='job-card__content')

    jobs = []
    for job in job_listings:
        job_ele = job.find('a', {"class": "line-clamp-1"})
        job_link = f"https://www.1111.com.tw{job_ele['href']}" if job_ele else None
        job_name = job_ele.find("h2", {"class": "text-[18px]"}).text

        company_and_category = job.find("a", {"class": "leading-[1.6]"})
        company = company_and_category.h2.text
        category = company_and_category.h3.text

        job_tags = job.find_all("div", class_="tag normal")
        job_tags_text = [tag.find("div", class_="pt-1").text for tag in job_tags]
        job_content = job.find("p", class_="text-base").text.replace("\n", "").strip()

        [location_ele, salary_ele, education_ele, experience_ele] = job.find_all("div", class_="job-card-condition__item")
        location = location_ele.find("h4", class_="job-card-condition__text").text
        salary = salary_ele.find("h4", class_="job-card-condition__text").text if salary_ele.find("h4", class_="job-card-condition__text") else "面議"
        education = education_ele.find("h4", class_="job-card-condition__text").text if education_ele.find("h4", class_="job-card-condition__text") else "學歷不拘"
        experience = experience_ele.find("h4", class_="job-card-condition__text").text if experience_ele.find("h4", class_="job-card-condition__text") else "經驗不拘"
        
        newest_info = job.find("div", class_="job-summary").text
        applyer_count = newest_info.split("｜")[1]

        jobs.append({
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
        
    print(jobs)

if __name__ == "__main__":
    scraping_and_analysis_web()