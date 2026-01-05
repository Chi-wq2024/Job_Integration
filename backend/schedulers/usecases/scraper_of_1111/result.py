from marshmallow import Schema, fields


class ScraperParameter:
    def _get_title(obj):
        return obj.find("h2", {"class": "text-[18px]"}).text
    
    def _get_link(obj):
        return f"https://www.1111.com.tw{obj['href']}" if obj else None
    
    def _get_company(obj):
        company_and_category = obj.find("a", {"class": "leading-[1.6]"})
        company = company_and_category.h2.text
        return company
    
    def _get_content(obj):
        return obj.find("p", class_="text-base").text.replace("\n", "").strip()
    
    def _get_job_condition(obj):
        [location_ele, salary_ele, education_ele, experience_ele] = obj.find_all("div", class_="job-card-condition__item")
        
        address = location_ele.find(
            "a", class_="job-card-condition__text"
        ).text
        salary = salary_ele.find(
            "h4", class_="job-card-condition__text"
        ).text if salary_ele.find(
            "h4", class_="job-card-condition__text"
        ) else "面議"
        education = education_ele.find(
            "h4", class_="job-card-condition__text"
        ).text if education_ele.find(
            "h4", class_="job-card-condition__text"
        ) else "學歷不拘"
        experience = experience_ele.find(
            "a", class_="job-card-condition__text"
        ).text if experience_ele.find(
            "h4", class_="job-card-condition__text"
        ) else "經驗不拘"

        return address, salary, education, experience
    
    def _get_applyer_count(obj):
        newest_info = obj.find("div", class_="job-summary").text
        applyer_count = newest_info.split("｜")[1]
        return applyer_count
    
    @classmethod
    def parse_result(cls, job, area_id):

        # 1. 獲取個參數值
        obj = job.find('a', {"class": "line-clamp-1"})
        title = ScraperParameter._get_title(obj)
        job_link = ScraperParameter._get_link(obj)

        company = ScraperParameter._get_company(job)
        content = ScraperParameter._get_content(job)
        (address, salary, education, experience) = ScraperParameter._get_job_condition(job)
        applyer_count = ScraperParameter._get_applyer_count(job)
        origin = "1111"

        data = {
            "title": title,
            "job_link": job_link,
            "company": company,
            "content": content,
            "area_id": area_id,
            "address": address,
            "salary": salary,
            "edu_condition": education,
            "exp_condition": experience,
            "applyer_count": applyer_count,
            "origin": origin
        }

        return data
    
    