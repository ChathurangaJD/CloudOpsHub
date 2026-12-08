from unittest.mock import patch
from app import app
import pytest


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


@pytest.fixture
def cloud_enabled(monkeypatch):
    monkeypatch.setenv(
        "CLOUD_INTEGRATION_ENABLED", "true"
    )
    monkeypatch.setenv(
        "LOCAL_CLOUD_ENDPOINT",
        "http://127.0.0.1:4566"
    )


def sample_metrics(cpu=20.0, memory=40.0):
    return {
        "cpu": cpu,
        "memory": memory,
        "disk": 10.0,
        "uptime": 3600
    }


def test_cloud_disabled(client, monkeypatch):
    monkeypatch.delenv(
        "CLOUD_INTEGRATION_ENABLED",
        raising=False
    )

    response = client.post("/api/report")

    assert response.status_code == 503
    assert response.json["status"] == "disabled"


def test_report_upload(client, cloud_enabled):
    with patch(
        "app.collect_metrics",
        return_value=sample_metrics()
    ), patch(
        "cloud_service.upload_report",
        return_value="reports/test.json"
    ) as upload, patch(
        "cloud_service.send_alert"
    ) as alert:

        response = client.post("/api/report")

        assert response.status_code == 201
        assert response.json["status"] == "success"
        assert response.json["report_key"] == "reports/test.json"
        assert response.json["alerts"] == []

        upload.assert_called_once_with(sample_metrics())
        alert.assert_not_called()


def test_high_cpu_alert(client, cloud_enabled):
    with patch(
        "app.collect_metrics",
        return_value=sample_metrics(cpu=85.0)
    ), patch(
        "cloud_service.upload_report",
        return_value="reports/cpu.json"
    ), patch(
        "cloud_service.send_alert",
        return_value="cpu-message-id"
    ) as alert:

        response = client.post("/api/report")

        assert response.status_code == 201
        assert len(response.json["alerts"]) == 1
        assert response.json["alerts"][0]["type"] == "CPU"

        alert.assert_called_once_with(
            "High CPU Usage", 85.0
        )


def test_high_memory_alert(client, cloud_enabled):
    with patch(
        "app.collect_metrics",
        return_value=sample_metrics(memory=90.0)
    ), patch(
        "cloud_service.upload_report",
        return_value="reports/memory.json"
    ), patch(
        "cloud_service.send_alert",
        return_value="memory-message-id"
    ) as alert:

        response = client.post("/api/report")

        assert response.status_code == 201
        assert len(response.json["alerts"]) == 1
        assert response.json["alerts"][0]["type"] == "Memory"

        alert.assert_called_once_with(
            "High Memory Usage", 90.0
        )


def test_multiple_alerts(client, cloud_enabled):
    with patch(
        "app.collect_metrics",
        return_value=sample_metrics(
            cpu=85.0, memory=90.0
        )
    ), patch(
        "cloud_service.upload_report",
        return_value="reports/multiple.json"
    ), patch(
        "cloud_service.send_alert",
        return_value="test-message-id"
    ) as alert:

        response = client.post("/api/report")

        assert response.status_code == 201
        assert len(response.json["alerts"]) == 2
        assert alert.call_count == 2


def test_cloud_failure(client, cloud_enabled):
    with patch(
        "app.collect_metrics",
        return_value=sample_metrics()
    ), patch(
        "cloud_service.upload_report",
        side_effect=Exception("Connection failed")
    ):

        response = client.post("/api/report")

        assert response.status_code == 503
        assert response.json["status"] == "error"
