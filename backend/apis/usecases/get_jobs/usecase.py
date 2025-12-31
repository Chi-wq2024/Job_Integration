from typing import Optional

from db.models.members import Member
from db.models.jobs import Job
from db.models.areas import Area

class GetJobUseCase:

    @staticmethod
    def _get_area_id(data: dict)->Optional[int]:
        """獲取地區在資料庫中的ID"""
        area = Area.get_area(**data)
        return area.id
    
    def main(self, parameter: dict):

        data = {}
        # 獲取使用者資訊
        if parameter.get("token"):
            token = parameter.get("token")
            user: Member = Member.get_user_by_token(token)
            user_id = user.id

            data.update({"user_id": user_id})

        # 情況一: 使用者點擊地圖以搜尋地區中的職缺
        if "city" in parameter:
            # 1. 獲取城市所在的地區ID
            area_id = GetJobUseCase._get_area_id(parameter)
            data.update({
                "area_id": area_id,
            })

            # 2. 獲取地區的所有工作
            jobs = Job.get_jobs(**data)

        # 情況二: 使用者在輸入欄中輸入關鍵字進行搜尋
        elif "search" in parameter:
            keyword = parameter.get("search")
            jobs = Job.get_jobs_by_keyword(
                keyword, 
                user_id=user_id if parameter.get("token") else None
            )

        # 情況三: 使用者沒有進行任何操作
        else:
           jobs = Job.get_jobs(**data) 
        
        return jobs