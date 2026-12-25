import os

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.main import app
from app.models import Base

URL = os.getenv("TEST_DATABASE_URL", "")


@pytest.fixture
def engine():
    if "/eventcheck_test" not in URL:
        pytest.skip("TEST_DATABASE_URL doit viser eventcheck_test")
    engine = create_engine(URL)
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    yield engine
    engine.dispose()


@pytest.fixture
def api(engine):
    def override_get_db():
        with Session(engine) as db:
            yield db

    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    app.dependency_overrides.clear()
