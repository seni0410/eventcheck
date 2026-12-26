from sqlalchemy import text
from sqlalchemy.orm import Session

from app.services import open_meteo

OUTDOOR = {
    "title": "Conférence en plein air",
    "location": "Campus",
    "starts_at": "2027-01-15T09:00:00Z",
    "is_outdoor": True,
    "latitude": 36.64,
    "longitude": 4.9,
}
INDOOR = {**OUTDOOR, "is_outdoor": False, "latitude": None, "longitude": None}
SUNNY = {"temperature": 14.5, "weather_code": 0}


def login(api, email, role):
    api.post(
        "/auth/register",
        json={"email": email, "password": "motdepasse1", "role": role},
    )
    token = api.post(
        "/auth/login", json={"email": email, "password": "motdepasse1"}
    ).json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def fake_api(monkeypatch, result):
    calls = []

    def fake(latitude, longitude, client=None):
        calls.append((latitude, longitude))
        return result

    monkeypatch.setattr(open_meteo, "fetch_current_weather", fake)
    return calls


def make_event(api, org, payload):
    return api.post("/events", json=payload, headers=org).json()["id"]


def test_indoor_event_has_no_weather_and_no_api_call(api, monkeypatch):
    org = login(api, "org@estin.dz", "ORGANIZER")
    event_id = make_event(api, org, INDOOR)
    calls = fake_api(monkeypatch, SUNNY)

    response = api.get(f"/events/{event_id}/weather", headers=org)
    assert response.status_code == 200
    assert response.json()["available"] is False
    assert calls == []


def test_outdoor_event_returns_weather_and_uses_cache(api, monkeypatch):
    org = login(api, "org@estin.dz", "ORGANIZER")
    event_id = make_event(api, org, OUTDOOR)
    calls = fake_api(monkeypatch, SUNNY)

    first = api.get(f"/events/{event_id}/weather", headers=org).json()
    assert first == {"available": True, "temperature": 14.5, "condition": "Ciel dégagé"}

    second = api.get(f"/events/{event_id}/weather", headers=org).json()
    assert second == first
    assert len(calls) == 1


def test_expired_cache_calls_the_api_again(api, engine, monkeypatch):
    org = login(api, "org@estin.dz", "ORGANIZER")
    event_id = make_event(api, org, OUTDOOR)
    calls = fake_api(monkeypatch, SUNNY)

    api.get(f"/events/{event_id}/weather", headers=org)
    with Session(engine) as db:
        db.execute(
            text("UPDATE weather_cache SET fetched_at = now() - interval '1 hour'")
        )
        db.commit()
    api.get(f"/events/{event_id}/weather", headers=org)
    assert len(calls) == 2


def test_api_down_without_cache_returns_unavailable(api, monkeypatch):
    org = login(api, "org@estin.dz", "ORGANIZER")
    event_id = make_event(api, org, OUTDOOR)
    fake_api(monkeypatch, None)

    response = api.get(f"/events/{event_id}/weather", headers=org)
    assert response.status_code == 200
    assert response.json()["available"] is False


def test_api_down_serves_last_known_value(api, engine, monkeypatch):
    org = login(api, "org@estin.dz", "ORGANIZER")
    event_id = make_event(api, org, OUTDOOR)
    fake_api(monkeypatch, SUNNY)
    api.get(f"/events/{event_id}/weather", headers=org)
    with Session(engine) as db:
        db.execute(
            text("UPDATE weather_cache SET fetched_at = now() - interval '1 hour'")
        )
        db.commit()

    fake_api(monkeypatch, None)
    response = api.get(f"/events/{event_id}/weather", headers=org).json()
    assert response["available"] is True
    assert response["temperature"] == 14.5


def test_unknown_event_returns_404(api):
    org = login(api, "org@estin.dz", "ORGANIZER")
    assert api.get("/events/9999/weather", headers=org).status_code == 404


def test_weather_requires_authentication(api):
    assert api.get("/events/1/weather").status_code == 401
