# BEEP Job Feed API

A Python-based fresher job feed API built with **FastAPI**, featuring city-based filtering, role search, job deduplication, and newest-first sorting.

## Live Deployment

**Production API:**  
https://beep-job-feed-api-0bw9.onrender.com

**Interactive API Documentation (Swagger):**  
https://beep-job-feed-api-0bw9.onrender.com/docs

**OpenAPI Schema:**  
https://beep-job-feed-api-0bw9.onrender.com/openapi.json

> The root URL (`/`) does not serve a homepage. Use `/jobs` to access the API.

## Features

- Normalizes city names and aliases, including case-insensitive matching.
- Parses minimum experience correctly from experience ranges.
- Removes duplicate job postings using case-insensitive matching.
- Filters jobs by city and role.
- Supports fresher-only and all-job searches through the search function.
- Returns results sorted by newest posting date.
- Exposes job listings through a REST API with JSON responses.

## API Endpoints

Base URL: `https://beep-job-feed-api-0bw9.onrender.com`

| Method | Endpoint | Description |
|---|---|---|
| GET | `/jobs` | Retrieve fresher jobs |
| GET | `/jobs?city=Pune` | Filter jobs by city |
| GET | `/jobs?q=analyst` | Search jobs by role |
| GET | `/jobs?city=Pune&q=analyst` | Combine city and role filters |
| GET | `/docs` | Interactive Swagger documentation |
| GET | `/openapi.json` | OpenAPI specification |

### Example Request

```http
GET /jobs?city=Pune&q=analyst
```

Returns JSON containing fresher job postings in Pune whose titles contain "analyst", sorted by posting date in descending order.

## Tech Stack

- **Language:** Python
- **API Framework:** FastAPI
- **ASGI Server:** Uvicorn
- **Testing:** Pytest, FastAPI TestClient
- **Data Format:** JSON

## Project Structure

```text
beep-job-feed-api/
├── data/
│   └── jobs.json
├── jobfeed/
│   ├── __init__.py
│   ├── api.py
│   └── feed.py
├── tests/
│   ├── test_api.py
│   └── test_feed.py
├── .gitignore
├── ISSUE.md
├── NOTES.md
├── README.md
└── requirements.txt
```

## Local Setup

Clone the repository:

```bash
git clone https://github.com/HemanthChowdaryBezawada/beep-job-feed-api.git

cd beep-job-feed-api
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv

source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run Locally

Start the API server:

```bash
uvicorn jobfeed.api:app --reload
```

Access the local API:

- API: http://127.0.0.1:8000/jobs
- Swagger documentation: http://127.0.0.1:8000/docs

## Run Tests

Execute the test suite:

```bash
python -m pytest -v
```

**Test results:** 7 tests passed (3 original tests and 4 additional API tests).

## Implementation Notes

See [NOTES.md](NOTES.md) for a concise summary of the bugs fixed, implementation decisions, and scope.

## Deployment

The API is deployed on [Render](https://render.com/) and hosted from the `main` branch of this repository.

- Build command: `pip install -r requirements.txt`
- Start command: `uvicorn jobfeed.api:app --host 0.0.0.0 --port $PORT`

The service uses Render's free instance. It may take a short time to respond after a period of inactivity.

---

**Developed by Hemanth Chowdary Bezawada**

[GitHub Repository](https://github.com/HemanthChowdaryBezawada/beep-job-feed-api) · [Live API](https://beep-job-feed-api-0bw9.onrender.com/jobs) · [API Documentation](https://beep-job-feed-api-0bw9.onrender.com/docs)
