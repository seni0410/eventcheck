import threading
from datetime import datetime

from sqlalchemy import text
from sqlalchemy.orm import Session

from app.repositories import scans as scans_repo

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


def make_event(api, org, quota=5):
    event_id = api.post("/events", json=EVENT, headers=org).json()["id"]
    category = api.post(
        f"/events/{event_id}/categories",
        json={"name": "Standard", "quota": quota},
        headers=org,
    ).json()
    return event_id, category["id"]


def book(api, part, event_id, category_id):
    ticket_id = api.post(
        f"/events/{event_id}/tickets", json={"category_id": category_id}, headers=part
    ).json()["id"]
    token = api.get(f"/tickets/{ticket_id}/qr", headers=part).json()["token"]
    return ticket_id, token


def scan(api, org, event_id, token):
    return api.post("/scan", json={"event_id": event_id, "token": token}, headers=org)


def test_first_scan_is_valid_second_is_already_used(api, engine):
    org = login(api, "org@estin.dz", "ORGANIZER")
    part = login(api, "alice@estin.dz", "PARTICIPANT")
    event_id, category_id = make_event(api, org)
    ticket_id, token = book(api, part, event_id, category_id)

    first = scan(api, org, event_id, token)
    assert first.status_code == 200
    assert first.json()["result"] == "VALID"
    assert first.json()["ticket_id"] == ticket_id

    second = scan(api, org, event_id, token)
    assert second.json()["result"] == "ALREADY_USED"

    assert api.get("/me/tickets", headers=part).json()[0]["status"] == "USED"
    with Session(engine) as db:
        rows = (
            db.execute(text("SELECT result FROM scan_logs ORDER BY id")).scalars().all()
        )
    assert rows == ["VALID", "ALREADY_USED"]


def test_forged_token_is_invalid(api):
    org = login(api, "org@estin.dz", "ORGANIZER")
    event_id, _ = make_event(api, org)

    response = scan(api, org, event_id, "abc.def")
    assert response.status_code == 200
    assert response.json()["result"] == "INVALID"
    assert response.json()["ticket_id"] is None


def test_ticket_of_another_event_is_wrong_event(api):
    org = login(api, "org@estin.dz", "ORGANIZER")
    part = login(api, "alice@estin.dz", "PARTICIPANT")
    event_a, category_a = make_event(api, org)
    event_b, _ = make_event(api, org)
    _, token = book(api, part, event_a, category_a)

    response = scan(api, org, event_b, token)
    assert response.json()["result"] == "WRONG_EVENT"


def test_other_organizer_cannot_scan_my_event(api):
    owner = login(api, "owner@estin.dz", "ORGANIZER")
    other = login(api, "other@estin.dz", "ORGANIZER")
    event_id, _ = make_event(api, owner)

    assert scan(api, other, event_id, "abc.def").status_code == 403


def test_participant_cannot_scan(api):
    org = login(api, "org@estin.dz", "ORGANIZER")
    part = login(api, "alice@estin.dz", "PARTICIPANT")
    event_id, _ = make_event(api, org)

    assert scan(api, part, event_id, "abc.def").status_code == 403


def test_concurrent_scans_only_one_wins(api, engine):
    org = login(api, "org@estin.dz", "ORGANIZER")
    part = login(api, "alice@estin.dz", "PARTICIPANT")
    event_id, category_id = make_event(api, org)
    ticket_id, _ = book(api, part, event_id, category_id)

    workers = 5
    barrier = threading.Barrier(workers)
    results = []

    def worker():
        with Session(engine) as db:
            barrier.wait()
            results.append(scans_repo.use_ticket(db, ticket_id))
            db.commit()

    threads = [threading.Thread(target=worker) for _ in range(workers)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()

    assert results.count(True) == 1
    assert results.count(False) == workers - 1


def test_already_used_returns_time_of_first_scan(api):
    org = login(api, "org@estin.dz", "ORGANIZER")
    part = login(api, "alice@estin.dz", "PARTICIPANT")
    event_id, category_id = make_event(api, org)
    _, token = book(api, part, event_id, category_id)

    first = scan(api, org, event_id, token).json()
    second = scan(api, org, event_id, token).json()

    assert first["result"] == "VALID"
    assert second["result"] == "ALREADY_USED"
    assert first["used_at"] is not None
    assert second["used_at"] == first["used_at"]
    used_at = datetime.fromisoformat(second["used_at"])
    assert used_at < datetime.fromisoformat(second["scanned_at"])


def test_used_at_is_null_for_invalid_and_wrong_event(api):
    org = login(api, "org@estin.dz", "ORGANIZER")
    part = login(api, "alice@estin.dz", "PARTICIPANT")
    event_a, category_a = make_event(api, org)
    event_b, _ = make_event(api, org)
    _, token = book(api, part, event_a, category_a)

    invalid = scan(api, org, event_a, "abc.def").json()
    wrong_event = scan(api, org, event_b, token).json()

    assert invalid["used_at"] is None
    assert wrong_event["used_at"] is None
