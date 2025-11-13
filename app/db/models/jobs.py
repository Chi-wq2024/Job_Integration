from typing import List
from sqlalchemy import Column, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship, backref

from app.db.connector import DECLARATIVE_BASE
from app.db.connector import db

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

    @staticmethod
    def insert_job(**kwargs):
        db.session.add(Job(**kwargs))
        db.session.commit()

    @classmethod
    def get_jobs(cls, **kwargs)->List["Job"]:
        query = db.session.query(cls)

        if "area_id" in kwargs:
            query = query.filter(cls.area_id == kwargs["area_id"])

        return query.all()