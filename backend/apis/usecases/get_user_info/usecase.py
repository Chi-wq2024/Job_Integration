import jwt
from db.models.members import Member
from config import config

class GetUserInfoUsecase:

    @staticmethod
    def _process_raw_token(raw_token: str) -> str:
        """處理前端傳來的原始 token，去除 'Bearer ' 前綴"""
        if raw_token.startswith("Bearer "):
            return raw_token[7:]
        
        return raw_token

    @staticmethod
    def _decode_token(token: str) -> dict:
        """解碼並驗證 JWT token"""

        try:
            payload = jwt.decode(token, key=config.JWT_SECRET_KEY, algorithms=config.JWT_ALGORITHM)
        except jwt.ExpiredSignatureError:
            raise ValueError("Token has expired")
        except jwt.InvalidTokenError:
            raise ValueError("Invalid token")

        return payload
    
    def _get_user_info(self, payload: dict) -> dict:
        """根據解碼後的 payload 獲取使用者資訊"""
        user_email = payload.get("email")
        user = Member.get_member_by_email(user_email)
        user_info = {
            "username": user.username,
            "email": user.email,
        }

        return user_info

    def main(self, token: str) -> dict:
        """根據 token 獲取使用者資訊"""
        token = self._process_raw_token(token)

        try:
            payload = GetUserInfoUsecase._decode_token(token)
        except ValueError as e:
            result = {"success": False, "message": str(e)}
            return result
        
        user_info = self._get_user_info(payload)
        result = {"success": True, "data": user_info}

        return result