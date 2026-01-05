import jwt

from db.models.member_job_fav import MemberJobFavorite
from db.models.members import Member
from config import config

class AddJobAsUserFavoriteUseCase:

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

    @staticmethod
    def _get_user_id(payload: dict) -> int:
        """根據解碼後的 payload 獲取使用者資訊"""
        user_email = payload.get("email")
        user = Member.get_member_by_email(user_email)
        user_id = user.id

        return user_id
    
    def main(self, parameters: dict) -> dict:
        """使用者將職缺加入收藏"""
        token = parameters.get("token")
        job_id = parameters.get("job_id")

        # 1. 獲取使用者資訊
        try:
            payload = AddJobAsUserFavoriteUseCase._decode_token(token)
        except ValueError as e:
            result = {"success": False, "message": str(e)}
            return result
        
        user_id = AddJobAsUserFavoriteUseCase._get_user_id(payload)

        # 2. 檢查是否已收藏該職缺
        query = {
            "member_id": user_id,
            "job_id": job_id
        }
        records = MemberJobFavorite.get_record(**query)
        is_favorite = bool(records)
        if is_favorite:
            # 3. 已收藏則移除收藏
            MemberJobFavorite.remove_record(records[0])
            result = {"success": True, "message": "removed successfully"}
        else:
            # 4. 未收藏則新增收藏
            MemberJobFavorite.add_record(user_id, job_id)
            result = {"success": True, "message": "added successfully"}
        return result