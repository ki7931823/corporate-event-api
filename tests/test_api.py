"""Endpoint tests. Run from the project root with:  pytest -q

Tests use a temporary SQLite database (via DATABASE_URL) so they
never touch the real PostgreSQL data.
"""

import os
import sys

os.environ["DATABASE_URL"] = "sqlite:///./test_events.db"
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi.testclient import TestClient  # noqa: E402

from db import Base, engine  # noqa: E402
from main import app  # noqa: E402

Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)
client = TestClient(app)

EVENT = {
    "title": "Test Workshop",
    "description": "Capacity test event",
    "date": "2026-12-25",
    "location": "Main Hall",
    "capacity": 2,
}


def test_event_crud_and_registration_rules():
    # Create event -> 201
    created = client.post("/events", json=EVENT)
    assert created.status_code == 201
    event_id = created.json()["id"]

    # List + get -> 200
    assert client.get("/events").status_code == 200
    assert client.get(f"/events/{event_id}").status_code == 200

    # Pagination + search (bonus)
    assert client.get("/events?skip=0&limit=10&title=Test").status_code == 200

    # Update -> 200
    updated = client.put(f"/events/{event_id}", json={**EVENT, "location": "Hall B"})
    assert updated.status_code == 200
    assert updated.json()["location"] == "Hall B"

    # Register first attendee -> 201
    first = client.post(
        f"/events/{event_id}/registrations",
        json={"attendee_name": "Ali Khan", "attendee_email": "ali@example.com"},
    )
    assert first.status_code == 201

    # Duplicate email -> 409
    duplicate = client.post(
        f"/events/{event_id}/registrations",
        json={"attendee_name": "Ali Khan", "attendee_email": "ali@example.com"},
    )
    assert duplicate.status_code == 409

    # Second attendee fills capacity 2/2 -> 201, third -> 409
    second = client.post(
        f"/events/{event_id}/registrations",
        json={"attendee_name": "Sara Ahmed", "attendee_email": "sara@example.com"},
    )
    assert second.status_code == 201
    third = client.post(
        f"/events/{event_id}/registrations",
        json={"attendee_name": "Bilal Shah", "attendee_email": "bilal@example.com"},
    )
    assert third.status_code == 409

    # Non-existent event -> 404, invalid data -> 422
    missing = client.post(
        "/events/9999/registrations",
        json={"attendee_name": "No Event", "attendee_email": "no@example.com"},
    )
    assert missing.status_code == 404
    invalid = client.post(
        f"/events/{event_id}/registrations",
        json={"attendee_name": "", "attendee_email": "not-an-email"},
    )
    assert invalid.status_code == 422

    # Validation: capacity 0 and empty title -> 422
    assert client.post("/events", json={**EVENT, "capacity": 0}).status_code == 422
    assert client.post("/events", json={**EVENT, "title": "  "}).status_code == 422

    # List registrations -> 200 with exactly 2
    listed = client.get(f"/events/{event_id}/registrations")
    assert listed.status_code == 200
    assert len(listed.json()) == 2

    # Delete a registration -> 204, then delete the event -> 204
    reg_id = first.json()["id"]
    assert client.delete(f"/registrations/{reg_id}").status_code == 204
    assert client.delete(f"/events/{event_id}").status_code == 204
    assert client.get(f"/events/{event_id}").status_code == 404
