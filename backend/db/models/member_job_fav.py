from sqlalchemy import Column, Integer, ForeignKey, DateTime, func
from sqlalchemy.orm import relationship
from backend.db.connector import DECLARATIVE_BASE

class MemberJobFavorite(DECLARATIVE_BASE):
    __tablename__ = 'member_job_favorites'

    # 外來鍵：指向會員表
    member_id = Column(Integer, ForeignKey('members.id'), primary_key=True)
    # 外來鍵：指向職缺表
    job_id = Column(Integer, ForeignKey('jobs.id'), primary_key=True)
    
    favorited_at = Column(DateTime, default=func.now())
    
    # 建立關係：
    # back_populates 用於在兩個方向上建立雙向連接
    member = relationship("Member", back_populates="job_favorites")
    job = relationship("Job", back_populates="member_favorites")