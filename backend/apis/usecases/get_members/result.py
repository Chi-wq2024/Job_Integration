from typing import List

from backend.db.models.members import Member

class GetMemberResult:

    @staticmethod
    def _process_member_info(member: Member)->dict:
        member_info = {
            "member_id": member.id,
            "username": member.username,
            "account": member.email,
            "create_time": member.updated_at
        }
        return member_info
    def main(self, raw_data: List["Member"]):
        members = []

        for member in raw_data:
            member_info = GetMemberResult._process_member_info(member)
            members.append(member_info)

        return members