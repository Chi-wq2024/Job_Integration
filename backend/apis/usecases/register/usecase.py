from db.connector import db
from db.models.members import Member

class RegisterUsecase:
    def _check_email_exist(self, email: str) -> bool:
        """檢查信箱是否存在於資料庫中"""
        from db.models.members import Member

        email_exists = bool(
            db.session.query(Member)\
            .filter(Member.email == email).first()
        )

        return email_exists
    
    def main(self, parameters: dict) -> dict:
        """處理使用者註冊邏輯"""
        
        # 檢查信箱是否已存在
        email = parameters["email"]
        email_exists = self._check_email_exist(email)

        if email_exists:
            result = {"message": "Email already registered."}
        else:
            # 新增使用者到資料庫
            new_member = {
                "username": parameters["username"],
                "email": parameters["email"],
                "password_hash": parameters["password"]
            }

            Member.insert_member(**new_member)
            result = {"data": ""}

        return result
