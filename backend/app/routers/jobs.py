from fastapi import Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Job
from app.schemas import JobOut

@app.get("/jobs", response_model=list[JobOut])
def get_jobs(db: Session = Depends(get_db)):
    return db.query(Job).all()