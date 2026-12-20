"""Pydantic schemas: what the API accepts and returns.

Validation lives here, so bad data is rejected with 422 before it
ever reaches the database: empty titles, capacity of 0 or less,
invalid dates and malformed emails never get saved.
"""

from datetime import date as date_type
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field, field_validator


class EventCreate(BaseModel):
    """Data needed to create or update an event."""

    title: str = Field(..., min_length=1, max_length=200, examples=["Python Workshop"])
    description: Optional[str] = Field(None, examples=["Hands-on FastAPI training"])
    date: date_type = Field(..., examples=["2026-12-25"])
    location: str = Field(..., min_length=1, max_length=200, examples=["Main Hall"])
    capacity: int = Field(..., gt=0, examples=[50])

    @field_validator("title", "location")
    @classmethod
    def not_blank(cls, value: str) -> str:
        """Reject titles/locations that are only spaces."""
        if not value.strip():
            raise ValueError("must not be empty")
        return value.strip()


class EventOut(EventCreate):
    """An event as returned by the API, including its id."""

    id: int
    model_config = ConfigDict(from_attributes=True)


class RegistrationCreate(BaseModel):
    """Data needed to register one attendee for an event."""

    attendee_name: str = Field(..., min_length=1, max_length=200, examples=["Ali Khan"])
    attendee_email: str = Field(
        ...,
        pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$",
        examples=["ali@example.com"],
    )

    @field_validator("attendee_name")
    @classmethod
    def name_not_blank(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("must not be empty")
        return value.strip()


class RegistrationOut(RegistrationCreate):
    """A registration as returned by the API."""

    id: int
    event_id: int
    model_config = ConfigDict(from_attributes=True)
