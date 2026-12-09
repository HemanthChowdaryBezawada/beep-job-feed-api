from fastapi import FastAPI
from jobfeed.feed import load, search

app = FastAPI(title="Job Feed API")     

@app.get("/jobs")
def get_jobs(
    city: str | None = None,
    q: str | None = None,
):
    jobs = load()

    results = search(
        jobs,
        city=city,
        role_contains=q,
    )

    return results