from dataclasses import asdict, dataclass
from marshmallow import Schema, fields, post_load

from db.models.areas import Area

# 這個檔案負責將 104人力銀行的爬蟲結果進行結構化定義
class ScraperParameter:

    @staticmethod
    def _get_title(obj):
        return obj.get("jobNameSnippet")

    def _get_company(obj):
        return obj.get("custName")

    def _get_job_link(obj):
        return obj.get("link", {}).get("job")

    def _get_content(obj):
        return obj.get("descSnippet", "").replace("\n", "")

    def _get_address(obj):
        return obj.get("jobAddrNoDesc") + obj.get("jobAddress")

    def _get_area_id(obj):
        continent, country, city = Area.process_area_name(obj.get("jobAddrNoDesc"))
        data = {
            "continent": continent,
            "country": country,
            "city": city
        }
        area: Area = Area.get_area(**data)

        return area.id if area else None

    def _get_salary(obj):
        return f"{obj.get('salaryLow')}至{obj.get('salaryHigh')}"

    def _get_edu_condition(obj):
        edu_code = min(obj.get("optionEdu", 0))
        mapping = {
            0: "不拘",
            1: "國中",
            2: "高中職",
            3: "專科",
            4: "大學",
            5: "碩士",
            6: "博士",
        }
        edu_condition = mapping.get(edu_code, "不拘")
        return f"{edu_condition}以上" if edu_condition != "不拘" else "不拘"

    def _get_exp_condition(obj):
        exp_condition = obj.get("period")
        return f"{exp_condition}年以上" if exp_condition > 0 else "不拘"

    def _get_applyer_count(obj):
        return obj.get("applyCnt")

    @classmethod
    def parse_result(cls, obj: dict):
        area_id = ScraperParameter._get_area_id(obj)

        if not area_id:
            return None
        
        title = ScraperParameter._get_title(obj)
        job_link = ScraperParameter._get_job_link(obj)
        company = ScraperParameter._get_company(obj)
        content = ScraperParameter._get_content(obj)
        address = ScraperParameter._get_address(obj)
        salary = ScraperParameter._get_salary(obj)
        edu_condition = ScraperParameter._get_edu_condition(obj)
        exp_condition = ScraperParameter._get_exp_condition(obj)
        applyer_count = ScraperParameter._get_applyer_count(obj)
        origin = "104"

        data = {
            "title": title,
            "job_link": job_link,
            "company": company,
            "content": content,
            "area_id": area_id,
            "address": address,
            "salary": salary,
            "edu_condition": edu_condition,
            "exp_condition": exp_condition,
            "applyer_count": applyer_count,
            "origin": origin
        }

        return data