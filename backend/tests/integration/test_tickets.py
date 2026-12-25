from app.core.qr import verify_qr_token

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


def make_event(api, org, quota=1):
    event_id = api.post("/events", json=EVENT, headers=org).json()["id"]
    category = api.post(
        f"/events/{event_id}/categories",
        json={"name": "Standard", "quota": quota},
        headers=org,
    ).json()
    return event_id, category["id"]


def test_book_then_list_then_get_valid_qr(api):
    org = login(api, "org@estin.dz", "ORGANIZER")
    part = login(api, "alice@estin.dz", "PARTICIPANT")
    event_id, category_id = make_event(api, org)

    booked = api.post(
        f"/events/{event_id}/tickets", json={"category_id": category_id}, headers=part
    )
    assert booked.status_code == 201
    assert booked.json()["status"] == "VALID"
    ticket_id = booked.json()["id"]

    mine = api.get("/me/tickets", headers=part).json()
    assert [t["id"] for t in mine] == [ticket_id]

    qr = api.get(f"/tickets/{ticket_id}/qr", headers=part)
    assert qr.status_code == 200
    assert verify_qr_token(qr.json()["token"]) == {
        "ticket_id": ticket_id,
        "event_id": event_id,
    }


def test_second_booking_for_same_event_returns_409(api):
    org = login(api, "org@estin.dz", "ORGANIZER")
    part = login(api, "alice@estin.dz", "PARTICIPANT")
    event_id, category_id = make_event(api, org, quota=5)
    body = {"category_id": category_id}

    api.post(f"/events/{event_id}/tickets", json=body, headers=part)
    again = api.post(f"/events/{event_id}/tickets", json=body, headers=part)
    assert again.status_code == 409
    assert again.json()["code"] == "ALREADY_BOOKED"


def test_sold_out_returns_409(api):
    org = login(api, "org@estin.dz", "ORGANIZER")
    alice = login(api, "alice@estin.dz", "PARTICIPANT")
    bob = login(api, "bob@estin.dz", "PARTICIPANT")
    event_id, category_id = make_event(api, org, quota=1)
    body = {"category_id": category_id}

    first = api.post(f"/events/{event_id}/tickets", json=body, headers=alice)
    assert first.status_code == 201
    full = api.post(f"/events/{event_id}/tickets", json=body, headers=bob)
    assert full.status_code == 409
    assert full.json()["code"] == "SOLD_OUT"


def test_category_of_another_event_returns_404(api):
    org = login(api, "org@estin.dz", "ORGANIZER")
    part = login(api, "alice@estin.dz", "PARTICIPANT")
    _, category_a = make_event(api, org)
    event_b, _ = make_event(api, org)

    wrong = api.post(
        f"/events/{event_b}/tickets", json={"category_id": category_a}, headers=part
    )
    assert wrong.status_code == 404
    assert wrong.json()["code"] == "CATEGORY_NOT_FOUND"


def test_organizer_cannot_book(api):
    org = login(api, "org@estin.dz", "ORGANIZER")
    event_id, category_id = make_event(api, org)
    denied = api.post(
        f"/events/{event_id}/tickets", json={"category_id": category_id}, headers=org
    )
    assert denied.status_code == 403


def test_someone_else_cannot_get_my_qr(api):
    org = login(api, "org@estin.dz", "ORGANIZER")
    alice = login(api, "alice@estin.dz", "PARTICIPANT")
    bob = login(api, "bob@estin.dz", "PARTICIPANT")
    event_id, category_id = make_event(api, org, quota=5)
    ticket_id = api.post(
        f"/events/{event_id}/tickets", json={"category_id": category_id}, headers=alice
    ).json()["id"]

    stolen = api.get(f"/tickets/{ticket_id}/qr", headers=bob)
    assert stolen.status_code == 404


def test_qr_requires_authentication(api):
    assert api.get("/tickets/1/qr").status_code == 401
