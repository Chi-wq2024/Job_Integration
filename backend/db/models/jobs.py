from enum import Enum
from typing import List, Optional
from sqlalchemy import (Column, ForeignKey, 
                        Integer, String, Text, 
                        and_, or_, case, UniqueConstraint)
from sqlalchemy import Enum as SAEnum
from sqlalchemy.orm import relationship, backref
from sqlalchemy.dialects.postgresql import insert

from db.connector import DECLARATIVE_BASE
from db.connector import db
from db.models.member_job_fav import MemberJobFavorite

class JobStatus(Enum):
    ACTIVE = "active"         # 在人力銀行上仍然存在
    INACTIVE = "inactive"

class JobOrigin(Enum):
    ONEONEONEONE = "1111"
    ONEOFOUR = "104"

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

    origin = Column(
        SAEnum(
            JobOrigin,
            name="job_origin_enum",
            values_callable=lambda x: [e.value for e in x],
            native_enum=True
        ),
        nullable=False
    )

    __table_args__ = (
        UniqueConstraint(
            "title", "company", "address", "origin",
            name="job_identity"
        ),
    )

    @staticmethod
    def insert_job(**kwargs):
        db.session.add(Job(**kwargs))
        db.session.commit()

    @classmethod
    def delete_missing_jobs(cls, jobs: list, origin: str):
        critical_info = [
            (
                job.get("title"), 
                job.get("company"), 
                job.get("address"), 
                job.get("origin")
            ) 
            for job in jobs
        ]

        conditions = [
            and_(
                cls.title == title,
                cls.company == company,
                cls.address == address,
                cls.origin == origin
            )
            for (title, company, address, origin) in critical_info
        ]
        
        finding_jobs = [job_id for (job_id,) in db.session.query(cls.id).filter(
            or_(*conditions)
        ).all()]
        
        all_active_jobs_in_db = cls.get_jobs(**{"origin": origin})
        deleted_jobs = [job for job in all_active_jobs_in_db if job.id not in finding_jobs]

        for job in deleted_jobs:
            job.status = JobStatus.INACTIVE.value

        db.session.commit()

    @classmethod
    def get_jobs(cls, **kwargs)->List["Job"]:
        
        if "user_id" in kwargs:
            user_id = kwargs.get("user_id")
            query = db.session.query(
                cls,
                case(
                    (MemberJobFavorite.job_id.isnot(None), True), 
                    else_=False
                ).label("like") 
            ).outerjoin(
                MemberJobFavorite, 
                and_(
                    MemberJobFavorite.member_id == user_id,
                    MemberJobFavorite.job_id == cls.id
                )
            )
        else:
            query = db.session.query(cls)

        if "area_id" in kwargs:
            query = query.filter(cls.area_id == kwargs.get("area_id"))

        if "origin" in kwargs:
            query = query.filter(cls.origin == kwargs.get("origin"))

        return query.filter(cls.status == JobStatus.ACTIVE.value).all()
    
    @classmethod
    def get_jobs_by_keyword(cls, keyword: str, user_id: Optional[int])->List["Job"]:

        if user_id:
            query = db.session.query(
                cls,
                case(
                    (MemberJobFavorite.job_id.isnot(None), True), 
                    else_=False
                ).label("like") 
            ).outerjoin(
                MemberJobFavorite, 
                and_(
                    MemberJobFavorite.member_id == user_id,
                    MemberJobFavorite.job_id == cls.id
                )
            )
        else:
            query = db.session.query(cls)

        query = query.filter(
            or_(
                cls.title.like(keyword),
                cls.company.like(keyword)
            )
        )

        return query.all()
    
    @classmethod
    def insert_on_conflict_do_update(cls, jobs: list):
        total_jobs = len(jobs)
        stmts = []
        for i in range(total_jobs):
            stmt = insert(cls).values(jobs[i])
            stmt = stmt.on_conflict_do_update(
                index_elements=[cls.title, cls.company, cls.address, cls.origin],
                set_={
                    c.key: getattr(stmt.excluded, c.key) 
                    for c in cls.__table__.columns 
                    if c.key != "id"
                }
            )
            stmts.append(stmt)

        try:
            for stmt in stmts:
                db.session.execute(stmt)
            db.session.commit()
        except Exception as e:
            db.session.rollback()
            print(f"Insert Error: {e}")