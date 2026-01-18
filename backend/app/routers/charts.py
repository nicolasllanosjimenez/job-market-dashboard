from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database import get_db
from app.models import Job

router = APIRouter(prefix="/charts", tags=["Charts"])

@router.get("/salary-trends")
def salary_trends(db: Session = Depends(get_db)):
    result = db.query(
        func.avg(Job.salary_min).label("avg_min"),
        func.avg(Job.salary_max).label("avg_max")
    ).one()

    return {
        "avg_min": round(result.avg_min or 0, 2),
        "avg_max": round(result.avg_max or 0, 2)
    }