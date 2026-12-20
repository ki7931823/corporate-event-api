"""SQLAlchemy database models: Event and Registration."""

from sqlalchemy import Column, Date, ForeignKey, Integer, String, Text, UniqueConstraint
from sqlalchemy.orm import relationship

from db import Base


class Event(Base):
    """A corporate event employees can register for."""

    __tablename__ = "events"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    date = Column(Date, nullable=False)
    location = Column(String(200), nullable=False)
    capacity = Column(Integer, nullable=False)

    registrations = relationship(
        "Registration", back_populates="event", cascade="all, delete-orphan"
    )


class Registration(Base):
    """One attendee registered for one event.

    The unique constraint stops the same email registering twice
    for the same event at database level as well as in services.py.
    """

    __tablename__ = "registrations"
    __table_args__ = (
        UniqueConstraint("event_id", "attendee_email", name="uq_event_email"),
    )

    id = Column(Integer, primary_key=True, index=True)
    event_id = Column(Integer, ForeignKey("events.id"), nullable=False)
    attendee_name = Column(String(200), nullable=False)
    attendee_email = Column(String(320), nullable=False)

    event = relationship("Event", back_populates="registrations")
