from pathlib import Path
from fastapi import FastAPI
from jobfeed.feed import load, search

app = FastAPI(title="Beep Job Feed")
DATA = Path(__file__).resolve().parent / "data" / "jobs.json"

@app.get("/")
def home():
    return {"message": "Job Feed API", "docs": "/docs", "example": "/jobs?city=Pune&q=analyst"}

@app.get("/jobs")
def get_jobs(city: str | None = None, q: str | None = None, fresher_only: bool = True):
    return search(load(DATA), city=city, role_contains=q, fresher_only=fresher_only)
