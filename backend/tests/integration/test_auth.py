import os

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.main import app
from app.models import Base

URL = os.getenv("TEST_DATABASE_URL", "")
USER = {"email": "alice@estin.dz", "password": "motdepasse1", "role": "PARTICIPANT"}


@pytest.fixture
def client():
    if "/eventcheck_test" not in URL:
        pytest.skip("TEST_DATABASE_URL doit viser eventcheck_test")
    engine = create_engine(URL)
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)

    def override_get_db():
        with Session(engine) as db:
            yield db

    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    app.dependency_overrides.clear()
    engine.dispose()


def test_register_then_login_and_me(client):
    created = client.post("/auth/register", json=USER)
    assert created.status_code == 201
    assert "password" not in created.json()

    login = client.post("/auth/login", json=USER)
    assert login.status_code == 200
    token = login.json()["access_token"]

    me = client.get("/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert me.status_code == 200
    assert me.json()["email"] == "alice@estin.dz"


def test_duplicate_email_returns_409(client):
    client.post("/auth/register", json=USER)
    again = client.post("/auth/register", json=USER)
    assert again.status_code == 409
    assert again.json()["code"] == "EMAIL_TAKEN"


def test_wrong_password_returns_401(client):
    client.post("/auth/register", json=USER)
    bad = client.post("/auth/login", json={**USER, "password": "mauvais-mot-de-passe"})
    assert bad.status_code == 401
    assert bad.json()["code"] == "INVALID_CREDENTIALS"


def test_me_without_token_returns_401(client):
    assert client.get("/auth/me").status_code == 401


def test_register_rejects_password_over_72_bytes(client):
    # 40 caractères accentués = 80 octets : passe max_length=64, mais pas bcrypt
    too_long = {**USER, "password": "é" * 40}
    assert client.post("/auth/register", json=too_long).status_code == 422


def test_register_accepts_password_of_exactly_72_bytes(client):
    exactly = {**USER, "password": "é" * 36}
    assert client.post("/auth/register", json=exactly).status_code == 201


def test_login_with_password_over_72_bytes_returns_401(client):
    client.post("/auth/register", json=USER)
    response = client.post("/auth/login", json={**USER, "password": "a" * 100})
    assert response.status_code == 401
    assert response.json()["code"] == "INVALID_CREDENTIALS"
