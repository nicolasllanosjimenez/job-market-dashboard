import requests
import os
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

APP_ID = os.getenv("ADZUNA_APP_ID")
APP_KEY = os.getenv("ADZUNA_APP_KEY")

BASE_URL = "https://api.adzuna.com/v1/api/jobs/us/search/1"

PARAMS = {
    "app_id": APP_ID,
    "app_key": APP_KEY,
    "what": "software engineer",
    "results_per_page": 20,
    "content-type": "application/json"
}

def fetch_jobs():
    response = requests.get(BASE_URL, params=PARAMS)
    response.raise_for_status()
    return response.json()["results"]

def transform_job(job):
    posted_raw = job.get("created")
    posted_date = datetime.strptime(posted_raw, "%Y-%m-%dT%H:%M:%SZ") if posted_raw else None
    return {
        "title": job.get("title"),
        "company": job.get("company", {}).get("display_name"),
        "location": job.get("location", {}).get("display_name"),
        "salary_min": job.get("salary_min"),
        "salary_max": job.get("salary_max"),
        "description": job.get("description"),
        "posted_date": posted_date,
        "source": "Adzuna"
    }

if __name__ == "__main__":
    jobs = fetch_jobs()
    cleaned_jobs = [transform_job(job) for job in jobs]
    print(cleaned_jobs[0])