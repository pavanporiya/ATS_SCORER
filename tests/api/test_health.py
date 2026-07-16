"""
Tests for the health check endpoint.
"""

from fastapi.testclient import TestClient


def test_health_check_returns_ok(client: TestClient) -> None:
    """Health endpoint should return 200 with status 'ok'."""
    response = client.get("/api/v1/health")
    assert response.status_code == 200

    data = response.json()
    assert data["status"] == "ok"
    assert "version" in data


def test_health_check_includes_version(client: TestClient) -> None:
    """Health endpoint should return the current app version."""
    response = client.get("/api/v1/health")
    data = response.json()
    assert data["version"] == "0.1.0"


def test_health_check_has_no_database_field(client: TestClient) -> None:
    """Health endpoint should NOT include a database field (stateless app)."""
    response = client.get("/api/v1/health")
    data = response.json()
    assert "database" not in data
