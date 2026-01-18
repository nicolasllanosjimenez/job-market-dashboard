from pydantic import BaseModel
from typing import Optional
from datetime import date

class JobOut(BaseModel):
    id: int
    title: Optional[str]
    company: Optional[str]
    location: Optional[str]
    salary_min: Optional[float]
    salary_max: Optional[float]
    description: Optional[str]
    posted_date: Optional[date]
    source: Optional[str]

    class Config:
        from_attributes = True