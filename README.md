# BEEP Job Feed API

A Python-based fresher job feed with city and role filtering, built using FastAPI.

## Features

- Normalizes city names and aliases.
- Parses experience requirements correctly.
- Removes duplicate job postings.
- Filters jobs by city and role.
- Supports fresher-only and all-job searches.
- Returns results sorted by newest posting date.

## Tech Stack

- Python
- FastAPI
- Uvicorn
- Pytest

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install fastapi uvicorn pytest httpx
```

## Run the API

```bash
uvicorn jobfeed.api:app --reload
```

API base URL: `http://127.0.0.1:8000`

## Endpoints

| Endpoint | Description |
|---|---|
| `GET /jobs` | Retrieve fresher jobs |
| `GET /jobs?city=Pune` | Filter by city |
| `GET /jobs?q=analyst` | Search by role |
| `GET /jobs?city=Pune&q=analyst` | Combine filters |

Interactive API documentation: `http://127.0.0.1:8000/docs`

## Run Tests

```bash
python -m pytest -v
```

## Project Structure

```text
job-feed-starter/
├── data/
│   └── jobs.json
├── jobfeed/
│   ├── api.py
│   └── feed.py
├── tests/
│   ├── test_api.py
│   └── test_feed.py
├── .gitignore
├── ISSUE.md
├── NOTES.md
└── README.md
```