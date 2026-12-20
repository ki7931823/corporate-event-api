"""Business logic and database operations.

All rules live here, not in the routes (main.py):
- an event that does not exist gives 404
- the same email cannot register twice for one event (409)
- registrations cannot exceed the event capacity (409)
"""

from datetime import date
from typing import Optional

from fastapi import HTTPException
from sqlalchemy.orm import Session

import models
import schemas


# ---------------- Events ----------------

def create_event(db: Session, data: schemas.EventCreate) -> models.Event:
    """Create and save a new event."""
    event = models.Event(**data.model_dump())
    db.add(event)
    db.commit()
    db.refresh(event)
    return event


def list_events(
    db: Session,
    skip: int = 0,
    limit: int = 10,
    title: Optional[str] = None,
    event_date: Optional[date] = None,
):
    """List events with pagination and optional title/date filters (bonus)."""
    query = db.query(models.Event)
    if title:
        query = query.filter(models.Event.title.ilike(f"%{title}%"))
    if event_date:
        query = query.filter(models.Event.date == event_date)
    return query.offset(skip).limit(limit).all()


def get_event(db: Session, event_id: int) -> models.Event:
    """Return one event, or raise 404 if it does not exist."""
    event = db.query(models.Event).filter(models.Event.id == event_id).first()
    if event is None:
        raise HTTPException(status_code=404, detail="Event not found")
    return event


def update_event(db: Session, event_id: int, data: schemas.EventCreate) -> models.Event:
    """Replace an existing event's fields."""
    event = get_event(db, event_id)
    for field, value in data.model_dump().items():
        setattr(event, field, value)
    db.commit()
    db.refresh(event)
    return event


def delete_event(db: Session, event_id: int) -> None:
    """Delete an event and, by cascade, its registrations."""
    event = get_event(db, event_id)
    db.delete(event)
    db.commit()


# ---------------- Registrations ----------------

def register_attendee(
    db: Session, event_id: int, data: schemas.RegistrationCreate
) -> models.Registration:
    """Register one attendee, enforcing all three business rules."""
    event = get_event(db, event_id)  # rule: event must exist (404)

    duplicate = (
        db.query(models.Registration)
        .filter(
            models.Registration.event_id == event_id,
            models.Registration.attendee_email == data.attendee_email,
        )
        .first()
    )
    if duplicate is not None:  # rule: no duplicate registration
        raise HTTPException(
            status_code=409, detail="This email is already registered for this event"
        )

    current_count = (
        db.query(models.Registration)
        .filter(models.Registration.event_id == event_id)
        .count()
    )
    if current_count >= event.capacity:  # rule: capacity limit
        raise HTTPException(status_code=409, detail="Event is full")

    registration = models.Registration(event_id=event_id, **data.model_dump())
    db.add(registration)
    db.commit()
    db.refresh(registration)
    return registration


def list_registrations(db: Session, event_id: int):
    """List registrations for an event (404 if the event does not exist)."""
    get_event(db, event_id)
    return (
        db.query(models.Registration)
        .filter(models.Registration.event_id == event_id)
        .all()
    )


def delete_registration(db: Session, registration_id: int) -> None:
    """Cancel one registration, or raise 404 if it does not exist."""
    registration = (
        db.query(models.Registration)
        .filter(models.Registration.id == registration_id)
        .first()
    )
    if registration is None:
        raise HTTPException(status_code=404, detail="Registration not found")
    db.delete(registration)
    db.commit()
