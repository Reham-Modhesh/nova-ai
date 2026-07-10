from sqlalchemy import Column, Integer, Float, String
from app.database.database import Base


class Mission(Base):
    __tablename__ = "missions"

    id = Column(Integer, primary_key=True, index=True)

    mission_name = Column(String)

    agency = Column(String)

    destination = Column(String)

    mission_category = Column(String)

    crew_type = Column(String)

    duration = Column(Integer)

    success_probability = Column(Float)

    risk_score = Column(Float)

    recommendation = Column(String)