from sqlalchemy import Column, Integer, String, UniqueConstraint
from app.db.connector import DECLARATIVE_BASE, db


class Area(DECLARATIVE_BASE):
    __tablename__ = 'areas'

    id = Column(Integer, primary_key=True, autoincrement=True)
    continent = Column(String, nullable=False)
    country = Column(String, nullable=True)
    city = Column(String, nullable=True)

    @staticmethod
    def insert_area(**kwargs):
        db.session.add(Area(**kwargs))
        db.session.commit()

    @staticmethod
    def get_area(**kwargs)->list["Area"]:
        
        query = db.session.query(Area)
        if "continent" in kwargs:
            query = query.filter(Area.continent == kwargs["continent"])
        if "country" in kwargs:
            query = query.filter(Area.country == kwargs["country"])
        if "city" in kwargs:
            query = query.filter(Area.city == kwargs["city"])
        
        return query.all()
        