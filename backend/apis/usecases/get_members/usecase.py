from typing import List

from backend.db.connector import db
from backend.db.models.jobs import Job
from backend.db.models.members import Member


class GetMemberUseCase:
    
    @staticmethod
    def _get_all_members()->List["Member"]:
        members: List["Member"] = db.session.query(Member).all()
        return members
    
    def main(self, query: dict={})->List["Member"]:
        """獲取系統中所有會員資訊"""
        return GetMemberUseCase._get_all_members()