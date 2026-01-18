from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from .database import engine, Base, SessionLocal
from .models import Job
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Job Market Analytics API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)


# Dependency para DB
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def root():
    return {"message": "API is running"}

from fastapi import Query
from .schemas import JobOut

@app.get("/jobs", response_model=list[JobOut])
def get_jobs(
    location: str | None = Query(default=None),
    company: str | None = Query(default=None),
    keyword: str | None = Query(default=None),
    limit: int = Query(default=50, le=100),
    db: Session = Depends(get_db)
):
    query = db.query(Job)

    if location:
        query = query.filter(Job.location.ilike(f"%{location}%"))

    if company:
        query = query.filter(Job.company.ilike(f"%{company}%"))

    if keyword:
        query = query.filter(Job.title.ilike(f"%{keyword}%"))

    jobs = query.limit(limit).all()
    return jobs

from sqlalchemy import func

@app.get("/stats")
def job_stats(db: Session = Depends(get_db)):
    total_jobs = db.query(func.count(Job.id)).scalar()

    jobs_by_company = (
        db.query(Job.company, func.count(Job.id))
        .group_by(Job.company)
        .order_by(func.count(Job.id).desc())
        .limit(10)
        .all()
    )

    jobs_by_location = (
        db.query(Job.location, func.count(Job.id))
        .group_by(Job.location)
        .order_by(func.count(Job.id).desc())
        .limit(10)
        .all()
    )

    return {
        "total_jobs": total_jobs,
        "top_companies": [
            {"company": c, "count": n} for c, n in jobs_by_company
        ],
        "top_locations": [
            {"location": l, "count": n} for l, n in jobs_by_location
        ],
    }

@app.get("/charts/salaries")
def salary_distribution(db: Session = Depends(get_db)):
    jobs = db.query(Job.salary_min, Job.salary_max).all()

    return [
        {
            "min": j.salary_min,
            "max": j.salary_max
        }
        for j in jobs if j.salary_min and j.salary_max
    ]

from app.routers import charts

app.include_router(charts.router)