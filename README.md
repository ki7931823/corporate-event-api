# Corporate Event Management System

FastAPI + PostgreSQL backend for managing corporate events and attendee
registrations, built for AI Agentic Cohort 38, Assignment #3.

## Features

- Event CRUD: create, list, get, update, delete events
- Registrations with business rules:
  - no duplicate registration (same email, same event) -> `409`
  - capacity limit cannot be exceeded -> `409`
  - cannot register for a non-existent event -> `404`
- Pydantic validation (non-empty title, valid date, capacity > 0,
  valid email) -> invalid data returns `422`
- Pagination and search/filter bonus:
  `GET /events?skip=0&limit=10`, `?title=Python`, `?date=2026-12-25`
- Swagger/OpenAPI documentation at `/docs`
- pytest tests for the main endpoints and error cases

## Project structure

| File | Purpose |
| --- | --- |
| `db.py` | Database connection, engine, session (`get_db`) |
| `models.py` | SQLAlchemy models: `Event`, `Registration` |
| `schemas.py` | Pydantic request/response schemas and validation |
| `services.py` | Business logic and database operations |
| `main.py` | FastAPI app and route definitions |
| `tests/test_api.py` | pytest endpoint tests |

## Setup

1. Create and activate a virtual environment:

   ```powershell
   python -m venv venv
   venv\Scripts\activate
   ```

2. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

3. Create the PostgreSQL database:

   ```powershell
   psql -U postgres -c "CREATE DATABASE events_db;"
   ```

4. Set your database connection string. Either edit the default in
   `db.py`, or set the environment variable (replace `password`
   with your own PostgreSQL password):

   ```powershell
   $env:DATABASE_URL = "postgresql+psycopg2://postgres:password@localhost:5432/events_db"
   ```

5. Run the API:

   ```powershell
   uvicorn main:app --reload
   ```

6. Open Swagger UI in the browser: <http://127.0.0.1:8000/docs>

## API endpoints

| Method | Path | Purpose | Success |
| --- | --- | --- | --- |
| POST | `/events` | Create an event | 201 |
| GET | `/events` | List events (pagination/filter) | 200 |
| GET | `/events/{id}` | Get one event | 200 |
| PUT | `/events/{id}` | Update an event | 200 |
| DELETE | `/events/{id}` | Delete an event | 204 |
| POST | `/events/{id}/registrations` | Register an attendee | 201 |
| GET | `/events/{id}/registrations` | List registrations | 200 |
| DELETE | `/registrations/{id}` | Cancel a registration | 204 |

Error codes: `404` not found, `409` duplicate registration or event
full, `422` validation error.

## Tests

```powershell
pytest -q
```

Tests run against a temporary SQLite database, so they never touch
the real PostgreSQL data.

## AI usage

AI tools were used as a development assistant for this assignment,
as allowed by the brief. Full disclosure is in `AI_USAGE.md`.
