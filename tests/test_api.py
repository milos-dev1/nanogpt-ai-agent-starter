from fastapi.testclient import TestClient
from app.main import app


def test_health_endpoint():
    response = TestClient(app).get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_home_page_is_served():
    response = TestClient(app).get("/")
    assert response.status_code == 200
    assert "NanoGPT AI Agent" in response.text


def test_agent_rejects_short_task():
    response = TestClient(app).post("/api/agent", json={"task": "x"})
    assert response.status_code == 422
