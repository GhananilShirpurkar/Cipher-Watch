import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from backend.db.base import Base
from backend.db.models import UserModel
from backend.db.session import get_db
from backend.main import app
from backend.user_auth import create_access_token

SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()


@pytest.fixture(scope="module", autouse=True)
def override_db_dependency():
    prev = app.dependency_overrides.get(get_db)
    app.dependency_overrides[get_db] = override_get_db
    yield
    if prev is not None:
        app.dependency_overrides[get_db] = prev
    else:
        app.dependency_overrides.pop(get_db, None)


@pytest.fixture(autouse=True)
def setup_db():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    db.add(UserModel(id="user_events_test", email="events@test.com", username="events_admin", password_hash="h"))
    db.commit()
    db.close()
    yield


client = TestClient(app)


def test_post_events_is_removed():
    """Verify legacy HTTP POST /api/events returns 405 Method Not Allowed."""
    response = client.post("/api/events", json={})
    assert response.status_code == 405


def test_get_events_endpoint():
    """Verify GET /api/events returns HTTP 200 list."""
    token = create_access_token("user_events_test", "events_admin")
    get_resp = client.get("/api/events", headers={"Authorization": f"Bearer {token}"})
    assert get_resp.status_code == 200
    assert isinstance(get_resp.json(), list)
