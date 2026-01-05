from db.models.jobs import Job


class GetMemberFavResult:

    @staticmethod
    def _parse_job_info(job: Job)->dict:
        info = {
            "id": job.id,
            "title": job.title,
            "link": job.job_link,
            "company": job.company,
            "address": job.address,
            "salary": job.salary,
            "like": True,
            "origin": job.origin.value
        }

        return info

    def main(self, jobs):

        result_list = []

        for _, job in jobs:
            job_info = GetMemberFavResult._parse_job_info(job)
            result_list.append(job_info)

        return {
            "success": True,
            "data": result_list
        }