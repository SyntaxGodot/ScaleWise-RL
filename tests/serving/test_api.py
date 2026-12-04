"""Tests for the FastAPI serving layer."""

import pytest
from fastapi.testclient import TestClient

from cloudrl.serving.app import create_app


@pytest.fixture
def client() -> TestClient:
    app = create_app()
    return TestClient(app)


def test_health_endpoint(client: TestClient) -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.text == "OK"


def test_predict_endpoint(client: TestClient) -> None:
    payload = {
        "observation": [0.5] * 11,
        "deterministic": True
    }
    response = client.post("/predict", json=payload)
    assert response.status_code == 200
    
    data = response.json()
    assert data["action"] in [0, 1, 2]
    assert data["model_version"] == "v1.0.0"
    assert "latency_ms" in data


def test_predict_invalid_input(client: TestClient) -> None:
    payload = {"observation": []}  # Empty list should fail validation
    response = client.post("/predict", json=payload)
    assert response.status_code == 422  # Unprocessable Entity