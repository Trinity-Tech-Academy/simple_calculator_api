import pytest 
from fastapi.testclient import TestClient

from main import app 
from api.dependencies import get_calculator
from calculator import Calculator

@pytest.fixture
def client():
    # Override the shared Calculator with a fresh instance per test, 
    # So history from one test can never bleed into another.
    
    fresh_calc = Calculator()
    app.dependency_overrides[get_calculator] = lambda: fresh_calc
    yield TestClient(app)
    app.dependency_overrides.clear()

def test_list_operations(client):
    response = client.get("/operations")
    assert response.status_code == 200 
    assert "multiply" in response.json()["operations"]

def test_compute_multiply(client):
    response = client.post(
        "/compute", json={"operation": "multiply", "a":6, "b":7}
    )
    assert response.status_code == 200 
    body = response.json()
    assert body["result"] == 42.0 
    assert body["symbol"] == "*"

def test_compute_sqrt_omits_b(client):
    response = client.post("/compute", json={"operation": "sqrt", "a":49})
    assert response.status_code == 200 
    assert response.json()["result"] == 7.0 

def test_divide_by_zero_returns_400(client):
    response = client.post(
        "/compute", json={"operation": "divide", "a":5, "b":0}
    )
    assert response.status_code == 400 
    assert "Division by zero" in response.json()["detail"]

def test_unknown_operation_returns_404(client):
    response = client.post(
        "/compute", json={"operation": "logarithm", "a":5, "b":2}
    )
    assert response.status_code == 404

def test_malformed_operand_returns_422(client):
    response = client.post(
        "/compute", json={"operation": "add", "a":"nope", "b":2}
    )
    assert response.status_code == 422 

def test_history_accumulates_and_clears(client):
    client.post("/compute", json={"operation": "add", "a":1, "b":2})
    client.post("/compute", json={"operation": "add", "a":3, "b":4})

    history = client.get("/history").json()
    assert len(history["entries"]) == 2 

    clear_response = client.delete("/history")
    assert clear_response.status_code == 204 

    history_after = client.get("/history").json()
    assert len(history_after["entries"]) == 0 