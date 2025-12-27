from db.connector import db
from config import config

class LoginUsecase:
    def _check_email_exist(self, email: str) -> bool:
        """檢查信箱是否存在於資料庫中"""
        from db.models.members import Member

        email_exists = bool(
            db.session.query(Member)\
            .filter(Member.email == email).first()
        )

        return email_exists
    
    def _generate_jwt_token(self, email: str) -> str:
        """生成 JWT token"""
        import jwt
        import datetime

        payload = {
            "email": email,
            "exp": datetime.datetime.utcnow() + datetime.timedelta(days=config.JWT_EXPIRE_DAYS),
        }
        token = jwt.encode(payload, config.JWT_SECRET_KEY, algorithm=config.JWT_ALGORITHM)
        return token
    
    def main(self, parameters: dict) -> dict:
        """處理使用者登入邏輯"""

        # 取得使用者輸入的信箱
        email = parameters["email"]

        # 確認是否已在資料庫中建立該信箱資訊
        if not self._check_email_exist(email):
            # 如果信箱不存在，要回傳信箱不存在的資訊
            result = {"message": "Email not found."}
        else:
            # 生成 jwt token
            result = {"token": self._generate_jwt_token(email)}

        return result

        

