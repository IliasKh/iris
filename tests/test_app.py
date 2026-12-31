from fastapi.testclient import TestClient
from app import app

client = TestClient(app)
OK = {"sepal_length": 5.1, "sepal_width": 3.5, "petal_length": 1.4, "petal_width": 0.2}

def test_error_then_success():
    assert client.post("/predict", json={}).status_code == 422
    assert client.post("/predict", json={**OK, "petal_width": -1}).status_code == 422
    r = client.post("/predict", json=OK)
    assert r.status_code == 200 and r.json()["label"] == "setosa"

def test_health_and_page():
    assert client.get("/health").json()["status"] == "ok"
    assert "Identifier" in client.get("/").text

def test_report():
    from app import flower_report
    assert flower_report(5, 2, 4, 1)["total_area"] == 14