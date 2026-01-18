from sqlalchemy import Column, Integer, String, Float, Date
from .database import Base

class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    company = Column(String)
    location = Column(String)
    salary_min = Column(Float)
    salary_max = Column(Float)
    description = Column(String)
    posted_date = Column(Date)
    source = Column(String)