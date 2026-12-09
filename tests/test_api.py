from fastapi.testclient import TestClient
from jobfeed.api import app

client = TestClient(app)


def test_get_all_jobs():
    response = client.get("/jobs")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_filter_jobs_by_city():
    response = client.get("/jobs?city=Pune")

    assert response.status_code == 200

    jobs = response.json()
    assert all(job["city"] == "Pune" for job in jobs)


def test_filter_jobs_by_role():
    response = client.get("/jobs?q=analyst")

    assert response.status_code == 200

    jobs = response.json()
    assert all("analyst" in job["title"].casefold() for job in jobs)


def test_combined_filters():
    response = client.get("/jobs?city=Pune&q=analyst")

    assert response.status_code == 200

    jobs = response.json()
    assert all(
        job["city"] == "Pune"
        and "analyst" in job["title"].casefold()
        for job in jobs
    )