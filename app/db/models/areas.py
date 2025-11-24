from sqlalchemy import Column, Integer, String, UniqueConstraint
from app.db.connector import DECLARATIVE_BASE, db


class Area(DECLARATIVE_BASE):
    __tablename__ = 'areas'
    __table_args__ = (
        UniqueConstraint(
            "continent",
            "country",
            "city",
            name="area_uc" 
        ),
    )

    id = Column(Integer, primary_key=True, autoincrement=True)
    continent = Column(String, nullable=False)
    country = Column(String, nullable=False)
    city = Column(String, nullable=False)

    @staticmethod
    def insert_area(**kwargs):
        db.session.add(Area(**kwargs))
        db.session.commit()

    @staticmethod
    def get_area(**kwargs)->list["Area"]:
        
        query = db.session.query(Area)
        if "continent" in kwargs:
            query.filter(Area.continent == kwargs["continent"])
        if "country" in kwargs:
            query.filter(Area.country == kwargs["country"])
        if "city" in kwargs:
            query.filter(Area.city == kwargs["city"])
        
        return query.all()
        