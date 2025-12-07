from enum import Enum
from typing import List
from sqlalchemy import Column, ForeignKey, Integer, String, Text, and_, or_
from sqlalchemy import Enum as SAEnum
from sqlalchemy.orm import relationship, backref
from sqlalchemy.dialects.postgresql import insert

from app.db.connector import DECLARATIVE_BASE
from app.db.connector import db

class JobStatus(Enum):
    ACTIVE = "active"         # 在人力銀行上仍然存在
    INACTIVE = "inactive"

class Job(DECLARATIVE_BASE):
    __tablename__ = 'jobs'

    id = Column(Integer, primary_key=True, autoincrement=True)
    company = Column(String, nullable=False)
    title = Column(String, nullable=False)
    job_link = Column(String, nullable=False, unique=True)
    content = Column(Text, nullable=False)
    address = Column(String, nullable=False)
    salary = Column(String, nullable=False)
    edu_condition = Column(String, nullable=False)
    exp_condition = Column(String, nullable=False)
    applyer_count = Column(Integer, nullable=False)

    area_id = Column(Integer, ForeignKey('areas.id'), nullable=False)
    area = relationship('Area', backref=backref('jobs', lazy=True))
    
    # 建立與會員的多對多關係，透過 MemberJobFavorite 表連接
    member_favorites = relationship("MemberJobFavorite", back_populates="job")

    @staticmethod
    def insert_job(**kwargs):
        db.session.add(Job(**kwargs))

    status = Column(
        SAEnum(
            JobStatus, 
            name="job_status_enum",
            values_callable=lambda x: [e.value for e in x],
            native_enum=True
        ), 
        nullable=False, 
        default=JobStatus.ACTIVE.value
    )

    @classmethod
    def delete_missing_jobs(cls, jobs: list):
        critical_info = [
            (
                job.get("title"), 
                job.get("company"), 
                job.get("address"), 
                job.get("job_link")
            ) 
            for job in jobs
        ]

        conditions = [
            and_(
                cls.title == title,
                cls.company == company,
                cls.address == address,
                cls.job_link == job_link
            )
            for (title, company, address, job_link) in critical_info
        ]
        
        finding_jobs = db.session.query(cls.id).filter(
            or_(*conditions)
        ).all()
        all_finding_jobs_in_db = cls.get_all_finding_jobs()
        deleted_jobs = [job for job in all_finding_jobs_in_db if job.id not in finding_jobs]

        for job in deleted_jobs:
            job.status = JobStatus.INACTIVE.value

        db.session.commit()