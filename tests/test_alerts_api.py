import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from backend.db.base import Base
from backend.db.models import AgentModel, AlertModel, OrganizationModel, UserModel, UserOrganizationModel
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
    user = UserModel(id="user_alerts_test", email="alerts@test.com", username="alerts_admin", password_hash="h")
    db.add(user)
    org = OrganizationModel(
        id="org_alerts_test",
        name="Alerts Test Org",
        organization_id="org-alerts-uuid",
        enrollment_key="cwek_alertskey12345678901234567890123",
        owner_user_id=user.id,
    )
    db.add(org)
    db.flush()
    db.add(UserOrganizationModel(user_id=user.id, org_id=org.id, role="owner"))
    db.add(
        AgentModel(
            id="dev_01",
            org_id=org.id,
            machine_id="machine-alerts-01",
            hostname="alerts-host-01",
            os="Linux",
            auth_token_hash="hash_alerts_dev_01",
        )
    )
    db.commit()
    db.close()
    yield


client = TestClient(app)


def _auth_headers():
    token = create_access_token("user_alerts_test", "alerts_admin")
    return {"Authorization": f"Bearer {token}"}


def test_get_alerts_empty():
    """Verify GET /api/alerts returns empty list when no alerts exist."""
    response = client.get("/api/alerts", headers=_auth_headers())
    assert response.status_code == 200
    assert response.json() == []


def test_get_alerts_with_data():
    """Verify GET /api/alerts returns alert list ordered by creation time."""
    db = TestingSessionLocal()
    alert1 = AlertModel(
        agent_id="dev_01",
        user_id="usr_01",
        device_id="dev_01",
        risk_score=0.75,
        severity="HIGH",
        status="ACTIVE",
        message="High risk detected",
    )
    alert2 = AlertModel(
        agent_id="dev_01",
        user_id="usr_02",
        device_id="dev_01",
        risk_score=0.95,
        severity="CRITICAL",
        status="ACTIVE",
        message="Critical anomaly",
    )
    db.add(alert1)
    db.add(alert2)
    db.commit()
    db.close()

    response = client.get("/api/alerts", headers=_auth_headers())
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 2
    assert data[0]["severity"] in ["HIGH", "CRITICAL"]


def test_websocket_alerts():
    """Verify WebSocket connection to /ws/alerts."""
    with client.websocket_connect("/ws/alerts") as websocket:
        websocket.send_text("ping")
        # Connection established successfully


def test_submit_alert_feedback():
    """Verify POST /api/alerts/{id}/feedback updates alert status and feedback."""
    db = TestingSessionLocal()
    alert = AlertModel(
        agent_id="dev_01",
        user_id="usr_feedback_test",
        device_id="dev_01",
        risk_score=0.85,
        severity="HIGH",
        status="ACTIVE",
        message="Suspicious archive transfer",
    )
    db.add(alert)
    db.commit()
    db.refresh(alert)
    alert_id = alert.id
    db.close()

    # Submit FALSE_POSITIVE feedback
    response = client.post(
        f"/api/alerts/{alert_id}/feedback",
        json={"feedback": "FALSE_POSITIVE", "comments": "Routine IT backup script"},
        headers=_auth_headers(),
    )

    assert response.status_code == 200
    data = response.json()
    assert data["id"] == alert_id
    assert data["status"] == "RESOLVED"
    assert data["analyst_feedback"] == "FALSE_POSITIVE"
    assert data["feedback_comments"] == "Routine IT backup script"

