from sqlalchemy import Column, Integer, ForeignKey, DateTime, func
from sqlalchemy.orm import relationship
from db.connector import DECLARATIVE_BASE

from db.connector import db

class MemberJobFavorite(DECLARATIVE_BASE):
    __tablename__ = 'member_job_favorites'

    id = Column(Integer, primary_key=True, autoincrement=True)

    # 外來鍵：指向會員表
    member_id = Column(Integer, ForeignKey('members.id'), primary_key=True)
    # 外來鍵：指向職缺表
    job_id = Column(Integer, ForeignKey('jobs.id'), primary_key=True)
    
    favorited_at = Column(DateTime, default=func.now())
    
    # 建立關係：
    # back_populates 用於在兩個方向上建立雙向連接
    member = relationship("Member", back_populates="job_favorites")
    job = relationship("Job", back_populates="member_favorites")

    def get_record(member_id: int, job_id: int) -> bool:
        """檢查會員是否已將該職缺加入收藏"""
        record = db.session.query(MemberJobFavorite)\
            .filter_by(member_id=member_id, job_id=job_id).first()
        
        return record
    
    def remove_record(record: "MemberJobFavorite") -> None:
        """移除會員的職缺收藏記錄"""
        db.session.delete(record)
        db.session.commit()

    def add_record(member_id: int, job_id: int) -> None:
        """新增會員的職缺收藏記錄"""
        new_favorite = MemberJobFavorite(member_id=member_id, job_id=job_id)
        db.session.add(new_favorite)
        db.session.commit()