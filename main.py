"""Corporate Event Management System API entry point.

Run with:  uvicorn main:app --reload
Swagger UI: http://127.0.0.1:8000/docs

Routes only receive requests and call services.py; all business
logic lives in services.py as the assignment requires.
"""

from datetime import date
from typing import List, Optional

from fastapi import Depends, FastAPI, Query, status
from sqlalchemy.orm import Session

import models
import schemas
import services
from db import Base, engine, get_db

# Create tables on startup if they do not exist yet.
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Corporate Event Management System",
    description="Create events, register attendees and track registrations.",
    version="1.0.0",
)


@app.get("/", tags=["Health"])
def health_check():
    """Simple check that the API is running."""
    return {"message": "Corporate Event Management API is running"}


# ---------------- Events ----------------

@app.post("/events", response_model=schemas.EventOut,
          status_code=status.HTTP_201_CREATED, tags=["Events"])
def create_event(data: schemas.EventCreate, db: Session = Depends(get_db)):
    """Create a new event."""
    return services.create_event(db, data)


@app.get("/events", response_model=List[schemas.EventOut], tags=["Events"])
def list_events(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    title: Optional[str] = None,
    event_date: Optional[date] = Query(None, alias="date"),
    db: Session = Depends(get_db),
):
    """List events. Supports pagination (?skip=0&limit=10) and
    filtering by title (?title=Python) or date (?date=2026-12-25)."""
    return services.list_events(db, skip=skip, limit=limit,
                                title=title, event_date=event_date)


@app.get("/events/{event_id}", response_model=schemas.EventOut, tags=["Events"])
def get_event(event_id: int, db: Session = Depends(get_db)):
    """Get one event by id (404 if it does not exist)."""
    return services.get_event(db, event_id)


@app.put("/events/{event_id}", response_model=schemas.EventOut, tags=["Events"])
def update_event(event_id: int, data: schemas.EventCreate,
                 db: Session = Depends(get_db)):
    """Update an existing event."""
    return services.update_event(db, event_id, data)


@app.delete("/events/{event_id}", status_code=status.HTTP_204_NO_CONTENT,
            tags=["Events"])
def delete_event(event_id: int, db: Session = Depends(get_db)):
    """Delete an event."""
    services.delete_event(db, event_id)
    return None


# ---------------- Registrations ----------------

@app.post("/events/{event_id}/registrations",
          response_model=schemas.RegistrationOut,
          status_code=status.HTTP_201_CREATED, tags=["Registrations"])
def register_attendee(event_id: int, data: schemas.RegistrationCreate,
                      db: Session = Depends(get_db)):
    """Register an attendee. 404 = no such event,
    409 = duplicate email or event full, 422 = invalid data."""
    return services.register_attendee(db, event_id, data)


@app.get("/events/{event_id}/registrations",
         response_model=List[schemas.RegistrationOut], tags=["Registrations"])
def list_registrations(event_id: int, db: Session = Depends(get_db)):
    """List everyone registered for an event."""
    return services.list_registrations(db, event_id)


@app.delete("/registrations/{registration_id}",
            status_code=status.HTTP_204_NO_CONTENT, tags=["Registrations"])
def delete_registration(registration_id: int, db: Session = Depends(get_db)):
    """Cancel one registration."""
    services.delete_registration(db, registration_id)
    return None
