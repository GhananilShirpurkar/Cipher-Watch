from unittest.mock import MagicMock, patch
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from backend.db.base import Base
from backend.db.models import AgentModel, AlertModel, EventModel, OrganizationModel, SessionModel, UserModel, UserOrganizationModel
from backend.db.session import get_db
from backend.llm.incident_explainer import IncidentExplainer
from backend.llm.prompt_builder import build_incident_prompt
from backend.main import app
from backend.user_auth import create_access_token

# In-memory SQLite DB for testing
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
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


client = TestClient(app)


@pytest.fixture(autouse=True)
def setup_db():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


def test_build_incident_prompt():
    session_payload = {
        "user_id": "test_user_99",
        "device_id": "dev_mac_01",
        "session_id": 42,
        "reconstructed_intent": "USB Exfiltration Staging",
        "risk_score": 0.88,
        "severity": "CRITICAL",
        "risk_breakdown": {
            "isolation_forest_score": 0.35,
            "rule_bonus_score": 0.40,
            "z_score_deviation": 0.13,
            "graph_pattern_score": 0.0,
        },
        "events": [
            {
                "timestamp": "2026-08-01T12:00:00",
                "event_type": "USB_INSERT",
                "metadata": {"vendor_id": "0x0781", "product_id": "0x5581"},
            },
            {
                "timestamp": "2026-08-01T12:02:00",
                "event_type": "FILE_CREATE",
                "metadata": {"extension": ".zip", "is_encrypted_archive": True, "file_size_bytes": 10485760},
            },
        ],
    }

    prompt = build_incident_prompt(session_payload)

    assert "test_user_99" in prompt
    assert "USB Exfiltration Staging" in prompt
    assert "88.0" in prompt
    assert "HIGH RISK EXFILTRATION DETECTED" in prompt
    assert "USB_INSERT" in prompt
    assert "FILE_CREATE" in prompt

    # Verify zero-content compliance
    assert "file_content" not in prompt.lower()
    assert "pixel_data" not in prompt.lower()


def test_incident_explainer_fallback():
    explainer = IncidentExplainer(api_key="")
    session_payload = {
        "user_id": "test_user_88",
        "device_id": "dev_win_02",
        "session_id": 10,
        "reconstructed_intent": "Mass Archive Staging",
        "risk_score": 0.75,
        "severity": "HIGH",
        "events": [
            {
                "event_type": "FILE_CREATE",
                "metadata": {"extension": ".7z", "is_encrypted_archive": True},
            }
        ],
    }

    explanation = explainer.generate_explanation(session_payload)

    assert "CipherWatch detected" in explanation
    assert "HIGH" in explanation
    assert "Mass Archive Staging" in explanation
    assert "Executive Overview" in explanation
    assert "Recommended SOC Actions" in explanation


def test_incident_explainer_with_mock_gemini_api():
    explainer = IncidentExplainer(api_key="mock_key_12345")

    mock_response = MagicMock()
    mock_response.text = "### Executive Overview\nMocked Gemini incident analysis report."

    with patch("google.genai.Client") as mock_genai_client_class:
        mock_client = MagicMock()
        mock_client.models.generate_content.return_value = mock_response
        mock_genai_client_class.return_value = mock_client

        session_payload = {
            "user_id": "test_user_77",
            "device_id": "dev_01",
            "session_id": 5,
            "reconstructed_intent": "Routine Workspace Activity",
            "risk_score": 0.20,
            "severity": "LOW",
            "events": [],
        }

        explanation = explainer.generate_explanation(session_payload)

        assert "Mocked Gemini incident analysis report." in explanation
        mock_client.models.generate_content.assert_called_once()


def test_alert_explanation_api_endpoint(monkeypatch):
    from backend.config import settings
    monkeypatch.setattr(settings, "GEMINI_API_KEY", "")
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    monkeypatch.delenv("GOOGLE_API_KEY", raising=False)

    db = TestingSessionLocal()
    user = UserModel(id="user_expl_test", email="expl@test.com", username="expl_admin", password_hash="h")
    db.add(user)
    org = OrganizationModel(
        id="org_expl_test",
        name="Expl Org",
        organization_id="org-expl-uuid",
        enrollment_key="cwek_explkey123456789012345678901234",
        owner_user_id=user.id,
    )
    db.add(org)
    db.flush()
    db.add(UserOrganizationModel(user_id=user.id, org_id=org.id, role="owner"))
    db.add(
        AgentModel(
            id="dev_test",
            org_id=org.id,
            machine_id="machine-expl-01",
            hostname="expl-host",
            os="Linux",
            auth_token_hash="hash_expl_dev_test",
        )
    )
    session = SessionModel(
        session_uuid="sess_test_123",
        user_id="user_api_test",
        event_count=1,
        reconstructed_intent="Cloud Exfiltration Staging",
        risk_score=0.90,
    )
    db.add(session)
    db.commit()
    db.refresh(session)
    session_id = session.id

    alert = AlertModel(
        agent_id="dev_test",
        session_id=session_id,
        user_id="user_api_test",
        device_id="dev_test",
        risk_score=0.90,
        severity="CRITICAL",
        status="ACTIVE",
        message="Critical anomaly detected",
    )
    db.add(alert)
    db.commit()
    db.refresh(alert)
    alert_id = alert.id
    db.close()

    token = create_access_token("user_expl_test", "expl_admin")
    response = client.get(
        f"/api/alerts/{alert_id}/explanation",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 200
    data = response.json()
    assert data["alert_id"] == alert_id
    assert data["session_id"] == session_id
    assert data["severity"] == "CRITICAL"
    assert "explanation" in data
    assert "CipherWatch detected" in data["explanation"] or "Cloud Exfiltration Staging" in data["explanation"]
