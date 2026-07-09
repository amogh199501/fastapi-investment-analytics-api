from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_performance_calculation():
    response = client.post(
        "/v1/analytics/performance",
        json={
            "investment_id": "INV-001",
            "investment_name": "Northwind Growth Fund",
            "commitment": 1500000,
            "paid_in_capital": 1000000,
            "distribution": 275000,
            "valuation": 950000,
        },
    )
    assert response.status_code == 200
    body = response.json()
    assert body["tvpi"] == 1.225
    assert body["dpi"] == 0.275
    assert body["rvpi"] == 0.95
    assert body["unfunded_commitment"] == 500000.0
