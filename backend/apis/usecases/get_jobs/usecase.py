from typing import Optional

from backend.db.models.jobs import Job
from backend.db.models.areas import Area

class GetJobUseCase:

    @staticmethod
    def _get_area_id(data: dict)->Optional[int]:
        """獲取地區在資料庫中的ID"""
        area = Area.get_area(**data)
        return area.id
    
    def main(self, parameter: dict):

        data = {}

        # 1. 獲取城市所在的地區ID
        if "city" in parameter:
            area_id = GetJobUseCase._get_area_id(parameter)
            data.update({"area_id": area_id})

        # 2. 獲取地區的所有工作
        jobs = Job.get_jobs(**data)

        return jobs