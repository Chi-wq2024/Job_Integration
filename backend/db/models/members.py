from sqlalchemy import Column, Integer, String, DateTime, func
from sqlalchemy.orm import relationship
import jwt

from db.connector import DECLARATIVE_BASE, db
from config import config

class Member(DECLARATIVE_BASE):
    __tablename__ = 'members'
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, nullable=False)
    email = Column(String, unique=True, nullable=False)
    password_hash = Column(String, nullable=False)
    created_at = Column(DateTime, default=func.now(), nullable=False)
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now(), nullable=False)
    
    # 建立與職缺的多對多關係，透過 MemberJobFavorite 表連接
    job_favorites = relationship("MemberJobFavorite", back_populates="member")

    @staticmethod
    def insert_member(**kwargs):
        new_member = Member(**kwargs)
        db.session.add(new_member)
        db.session.commit()

    @staticmethod
    def get_member_by_email(email: str):
        return db.session.query(Member).filter(Member.email == email).first()
    
    @staticmethod
    def get_user_by_token(token: str):

        # 1. 解讀 token
        try:
            payload = jwt.decode(token, key=config.JWT_SECRET_KEY, algorithms=config.JWT_ALGORITHM)
        except jwt.ExpiredSignatureError:
            raise ValueError("Token has expired")
        except jwt.InvalidTokenError:
            raise ValueError("Invalid token")
        
        # 2. 根據 payload 獲取使用者
        user_email = payload.get("email")
        user = Member.get_member_by_email(user_email)
        
        return user