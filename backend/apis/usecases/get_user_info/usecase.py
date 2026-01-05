from db.models.members import Member
from config import config

class GetUserInfoUsecase:

    @staticmethod
    def _process_raw_token(raw_token: str) -> str:
        """處理前端傳來的原始 token，去除 'Bearer ' 前綴"""
        token = raw_token.replace("Bearer ", "")
        return token

    def main(self, token: str) -> dict:
        """根據 token 獲取使用者資訊"""
        token = self._process_raw_token(token)
        
        try:
            user: Member = Member.get_user_by_token(token)
        except Exception as e:
            result = {"success": False, "error": str(e)}
            return result
        user_info = {
            "id": user.id,
            "username": user.username,
            "email": user.email,
        }
        result = {"success": True, "data": user_info}

        return result