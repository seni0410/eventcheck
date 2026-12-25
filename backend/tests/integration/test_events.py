from sqlalchemy import text
from sqlalchemy.orm import Session

EVENT = {
    "title": "Hackathon ESTIN",
    "location": "ESTIN",
    "starts_at": "2027-01-15T09:00:00Z",
}


def login(api, email, role):
    api.post(
        "/auth/register",
        json={"email": email, "password": "motdepasse1", "role": role},
    )
    token = api.post(
        "/auth/login", json={"email": email, "password": "motdepasse1"}
    ).json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_organizer_creates_event_with_category(api):
    org = login(api, "org@estin.dz", "ORGANIZER")
    created = api.post("/events", json=EVENT, headers=org)
    assert created.status_code == 201
    event_id = created.json()["id"]

    cat = api.post(
        f"/events/{event_id}/categories",
        json={"name": "Standard", "quota": 50},
        headers=org,
    )
    assert cat.status_code == 201
    assert cat.json()["sold"] == 0

    detail = api.get(f"/events/{event_id}", headers=org).json()
    assert detail["categories"][0]["quota"] == 50


def test_participant_cannot_create_event(api):
    part = login(api, "part@estin.dz", "PARTICIPANT")
    denied = api.post("/events", json=EVENT, headers=part)
    assert denied.status_code == 403
    assert denied.json()["code"] == "FORBIDDEN"


def test_events_require_authentication(api):
    assert api.get("/events").status_code == 401


def test_unknown_event_returns_404(api):
    org = login(api, "org@estin.dz", "ORGANIZER")
    missing = api.get("/events/9999", headers=org)
    assert missing.status_code == 404
    assert missing.json()["code"] == "EVENT_NOT_FOUND"


def test_other_organizer_cannot_modify_event(api):
    owner = login(api, "owner@estin.dz", "ORGANIZER")
    other = login(api, "other@estin.dz", "ORGANIZER")
    event_id = api.post("/events", json=EVENT, headers=owner).json()["id"]

    patch = api.patch(f"/events/{event_id}", json={"title": "Piraté"}, headers=other)
    assert patch.status_code == 403
    assert api.delete(f"/events/{event_id}", headers=other).status_code == 403


def test_owner_updates_and_deletes_event(api):
    org = login(api, "org@estin.dz", "ORGANIZER")
    event_id = api.post("/events", json=EVENT, headers=org).json()["id"]

    patch = api.patch(
        f"/events/{event_id}", json={"title": "Nouveau titre"}, headers=org
    )
    assert patch.status_code == 200
    assert patch.json()["title"] == "Nouveau titre"

    assert api.delete(f"/events/{event_id}", headers=org).status_code == 204
    assert api.get(f"/events/{event_id}", headers=org).status_code == 404


def test_cannot_delete_event_with_sold_tickets(api, engine):
    org = login(api, "org@estin.dz", "ORGANIZER")
    event_id = api.post("/events", json=EVENT, headers=org).json()["id"]
    api.post(
        f"/events/{event_id}/categories",
        json={"name": "Standard", "quota": 5},
        headers=org,
    )
    with Session(engine) as db:
        db.execute(text("UPDATE ticket_categories SET sold = 1"))
        db.commit()

    blocked = api.delete(f"/events/{event_id}", headers=org)
    assert blocked.status_code == 409
    assert blocked.json()["code"] == "EVENT_HAS_TICKETS"
