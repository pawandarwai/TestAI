"""
TestAI - Backend Test Suite for Liquid Prediction, Metrics, and Schemas
Uses FastAPI TestClient to test endpoints and validation.
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_endpoint():
    """Verify health endpoint responds with Backend OK."""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert data["message"] == "Backend OK"
    assert data["mode"] == "SIMULATED"


def test_predict_plain_water():
    """Verify prediction for drinking/tap water."""
    payload = {
        "ph": 7.20,
        "tds": 190.0,
        "conductivity": 290.0,
        "temperature": 24.5,
        "source": "simulated",
    }
    response = client.post("/api/liquid/predict", json=payload)
    assert response.status_code == 200
    data = response.json()

    assert data["label"] == "plain_water"
    assert 0.0 <= data["confidence"] <= 1.0
    assert len(data["top3"]) == 3
    assert data["top3"][0]["label"] == "plain_water"
    assert data["top3"][0]["probability"] == data["confidence"]

    # Check SHAP contributions
    assert "shap_contributions" in data
    assert all(k in data["shap_contributions"] for k in ["ph", "tds", "conductivity", "temperature"])

    # Water should NOT have milk adulteration estimate
    assert data["adulteration_estimate_if_milk"] is None
    assert data["source"] == "simulated"


def test_predict_fresh_milk():
    """Verify prediction for pure fresh milk."""
    payload = {
        "ph": 6.65,
        "tds": 1360.0,
        "conductivity": 4850.0,
        "temperature": 24.0,
        "source": "simulated",
    }
    response = client.post("/api/liquid/predict", json=payload)
    assert response.status_code == 200
    data = response.json()

    # Predicted class should be in milk classes
    assert data["label"] in ["fresh_milk", "adulterated_milk_10"]
    assert len(data["top3"]) == 3

    # Milk adulteration analysis MUST be present for milk
    milk_est = data["adulteration_estimate_if_milk"]
    assert milk_est is not None
    assert milk_est["is_milk"] is True
    assert 0.0 <= milk_est["estimated_water_percentage"] <= 40.0
    assert milk_est["severity_level"] in [
        "SAFE",
        "MILD_ADULTERATION",
        "MODERATE_ADULTERATION",
        "SEVERE_ADULTERATION",
    ]


def test_predict_adulterated_milk():
    """Verify detection and water dilution estimation for watered-down milk."""
    # Simulating 20% adulterated milk (lower conductivity ~3900 uS/cm)
    payload = {
        "ph": 6.75,
        "tds": 1180.0,
        "conductivity": 3800.0,
        "temperature": 23.0,
        "source": "simulated",
    }
    response = client.post("/api/liquid/predict", json=payload)
    assert response.status_code == 200
    data = response.json()

    assert "milk" in data["label"]
    milk_est = data["adulteration_estimate_if_milk"]
    assert milk_est is not None
    assert milk_est["estimated_water_percentage"] > 5.0


def test_predict_orange_juice():
    """Verify prediction for orange juice."""
    payload = {
        "ph": 3.80,
        "tds": 2180.0,
        "conductivity": 3250.0,
        "temperature": 22.0,
        "source": "simulated",
    }
    response = client.post("/api/liquid/predict", json=payload)
    assert response.status_code == 200
    data = response.json()

    assert data["label"] == "orange_juice"
    assert data["confidence"] > 0.80
    assert data["adulteration_estimate_if_milk"] is None


def test_get_metrics_endpoint():
    """Verify /api/metrics loads dynamically evaluated metrics from reports/metrics.json."""
    response = client.get("/api/metrics")
    assert response.status_code == 200
    data = response.json()

    assert "stratified_70_30" in data
    assert "cross_device_unseen_unit" in data
    assert "shap_importance" in data
    assert "accuracy" in data["stratified_70_30"]["ann"]
    assert "accuracy" in data["stratified_70_30"]["knn"]


def test_predict_invalid_inputs():
    """Verify Pydantic validation rejects negative or out-of-range sensor values."""
    # Negative pH
    bad_ph = {
        "ph": -1.5,
        "tds": 200.0,
        "conductivity": 300.0,
        "temperature": 24.0,
    }
    res = client.post("/api/liquid/predict", json=bad_ph)
    assert res.status_code == 422

    # Negative TDS
    bad_tds = {
        "ph": 7.0,
        "tds": -50.0,
        "conductivity": 300.0,
        "temperature": 24.0,
    }
    res = client.post("/api/liquid/predict", json=bad_tds)
    assert res.status_code == 422


def test_websocket_simulator():
    """Verify WebSocket /ws/simulator streams sensor data and handles liquid changes."""
    with client.websocket_connect("/ws/simulator") as websocket:
        data1 = websocket.receive_json()
        assert data1["source"] == "simulated"
        assert all(k in data1 for k in ["ph", "tds", "conductivity", "temperature", "source"])

        # Switch liquid to salt_water
        websocket.send_json({"liquid": "salt_water"})
        data2 = websocket.receive_json()
        assert data2["source"] == "simulated"
        assert data2["liquid"] == "salt_water"
