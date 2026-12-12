from fastapi.testclient import TestClient

from backend.app.main import app

client = TestClient(app)


def test_home_endpoint_returns_project_message() -> None:
    response = client.get("/")

    assert response.status_code == 200
    body = response.json()
    assert body["message"] == "Welcome to MahaSahayak AI"
    assert body["project_stage"] == "MAHA-003 - FastAPI database integration"


def test_health_endpoint_returns_ok() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
