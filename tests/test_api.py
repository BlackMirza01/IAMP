from fastapi.testclient import TestClient

from backend.api import app

client = TestClient(app)


def test_health_returns_ok():
    response = client.get("/health")
    assert response.json() == {"status": "ok"}


def test_history_rejects_a_limit_of_zero():
    response = client.get("/machines/M1/readings?limit=0")
    assert response.status_code == 422


def test_dashboard_page_is_served():
    response = client.get("/")
    assert response.status_code == 200
    assert "IAMP Dashboard" in response.text
