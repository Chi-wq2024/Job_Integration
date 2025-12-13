from sqlalchemy import Column, Integer, String, UniqueConstraint
from backend.db.connector import DECLARATIVE_BASE, db


class Area(DECLARATIVE_BASE):
    __tablename__ = 'areas'

    id = Column(Integer, primary_key=True, autoincrement=True)
    continent = Column(String, nullable=False)
    country = Column(String, nullable=True)
    city = Column(String, nullable=True)

    @classmethod
    def insert_area(cls, **kwargs):
        db.session.add(Area(**kwargs))
        db.session.commit()

    @classmethod
    def get_area(cls, **kwargs)->list["Area"]:
        
        query = db.session.query(Area)
        if "continent" in kwargs:
            query = query.filter(Area.continent == kwargs["continent"])
        if "country" in kwargs:
            query = query.filter(Area.country == kwargs["country"])
        if "city" in kwargs:
            query = query.filter(Area.city == kwargs["city"])
        
        return query.first()
    
    @classmethod
    def process_area_name(cls, input_area: str):

        continent, country, city = None, None, None
        
        if "市" in input_area:
            continent = "亞洲"
            country = "台灣"
            city = input_area.split("市")[0] + "市"

        if "縣" in input_area:
            continent = "亞洲"
            country = "台灣"
            city = input_area.split("縣")[0] + "縣"

        return continent, country, city

        
        