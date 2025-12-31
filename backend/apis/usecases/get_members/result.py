from typing import List

from db.models.members import Member

class GetMemberResult:

    @staticmethod
    def _process_member_info(member: Member)->dict:
        member_info = {
            "id": member.id,
            "username": member.username,
            "email": member.email,
            "created_at": member.created_at
        }
        return member_info
    def main(self, raw_data: List["Member"]):
        members = []

        for member in raw_data:
            member_info = GetMemberResult._process_member_info(member)
            members.append(member_info)

        return members