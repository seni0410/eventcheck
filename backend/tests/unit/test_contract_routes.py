from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_scan_returns_result():
    response = client.post("/scan", json={"event_id": 1, "token": "x.y"})
    assert response.status_code == 200
    assert response.json()["result"] == "VALID"
