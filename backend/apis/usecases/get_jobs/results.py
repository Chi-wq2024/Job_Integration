from typing import List
from marshmallow import Schema
from sqlalchemy.engine import Row

from db.models.jobs import Job

class GetJobResult:

    @staticmethod
    def _process_job(job: Job, like: bool)->dict:
        origin_value = job.origin.value if job.origin else None

        return {
            "id": job.id,
            "title": job.title,
            "link": job.job_link,
            "company": job.company,
            "address": job.address,
            "salary": job.salary,
            "like": like,
            "origin": origin_value
        }

    def main(self, jobs: List["Job"]):
        """將工作資訊整理成特定格式"""
        result_list = []
        
        for job in jobs:
            like = False

            if isinstance(job, Row):
                job, like = job

            job_info = GetJobResult._process_job(job, like)
            result_list.append(job_info)
        
        return result_list