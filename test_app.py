import pytest
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_home(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"MLOps Flask Prediction Service" in response.data


def test_predict(client):
    response = client.post("/predict", json={"features": [6]})
    assert response.status_code == 200
    data = response.get_json()
    assert "prediction" in data
    assert round(data["prediction"][0], 2) == 13.0
