from typing import List
from marshmallow import Schema

from backend.db.models.jobs import Job

class GetJobResult:

    @staticmethod
    def _process_job(job: Job)->dict:
        return {
            "title": job.title,
            "link": job.job_link,
            "company": job.company,
            "address": job.address,
            "salary": job.salary
        }

    def main(self, jobs: List["Job"]):
        """將工作資訊整理成特定格式"""
        result_list = []
        for job in jobs:
            job_info = GetJobResult._process_job(job)
            result_list.append(job_info)
        
        return result_list