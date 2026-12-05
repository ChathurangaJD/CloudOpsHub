
from app import app


def test_home():
    client = app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert b"CloudOpsHub" in response.data


def test_health():
    client = app.test_client()
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json()["status"] == "healthy"


def test_system_info():
    client = app.test_client()
    response = client.get("/api/system")

    assert response.status_code == 200

    data = response.get_json()

    assert "hostname" in data
    assert "os" in data
    assert "python_version" in data


def test_metrics():
    client = app.test_client()
    response = client.get("/api/metrics")

    assert response.status_code == 200

    data = response.get_json()

    assert 0 <= data["cpu"] <= 100
    assert 0 <= data["memory"] <= 100
    assert 0 <= data["disk"] <= 100
    assert data["uptime"] >= 0


def test_invalid_route():
    client = app.test_client()
    response = client.get("/invalid-route")

    assert response.status_code == 404

