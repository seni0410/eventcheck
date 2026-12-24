from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_register_returns_201():
    response = client.post(
        "/auth/register",
        json={"email": "a@estin.dz", "password": "motdepasse1", "role": "PARTICIPANT"},
    )
    assert response.status_code == 201
    assert response.json()["role"] == "PARTICIPANT"


def test_register_rejects_invalid_role():
    response = client.post(
        "/auth/register",
        json={"email": "a@estin.dz", "password": "motdepasse1", "role": "ADMIN"},
    )
    assert response.status_code == 422


def test_list_events_returns_categories():
    response = client.get("/events")
    assert response.status_code == 200
    assert response.json()[0]["categories"][0]["name"] == "Standard"


def test_book_ticket_returns_valid_status():
    response = client.post("/events/1/tickets", json={"category_id": 1})
    assert response.status_code == 201
    assert response.json()["status"] == "VALID"


def test_scan_returns_result():
    response = client.post("/scan", json={"event_id": 1, "token": "x.y"})
    assert response.status_code == 200
    assert response.json()["result"] == "VALID"
