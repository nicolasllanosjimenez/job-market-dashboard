from sqlalchemy.orm import Session

from app.database import SessionLocal, engine, Base
from app.models import Job
from etl.extract_adzuna import fetch_jobs, transform_job


def load_jobs():
    # 1️⃣ Crear tablas si no existen (CRÍTICO)
    Base.metadata.create_all(bind=engine)

    db: Session = SessionLocal()

    try:
        jobs = fetch_jobs()

        for job in jobs:
            data = transform_job(job)
            db_job = Job(**data)
            db.add(db_job)

        db.commit()
        print(f"✅ {len(jobs)} jobs cargados")

    except Exception as e:
        db.rollback()
        print("❌ Error cargando jobs:", e)
        raise

    finally:
        db.close()


if __name__ == "__main__":
    load_jobs()