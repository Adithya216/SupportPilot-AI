import uuid

from fastapi.testclient import TestClient

from app.api import app
from app.database import initialize_database


client = TestClient(app)


def setup_function():
    initialize_database()


def test_api_health_check():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "running"


def test_query_classification():
    response = client.post(
        "/api/classify",
        json={
            "question": "My payment failed during checkout"
        }
    )

    assert response.status_code == 200
    assert response.json()["category"] == "Billing"


def test_create_ticket():
    unique_email = f"{uuid.uuid4().hex}@example.com"

    response = client.post(
        "/api/tickets",
        json={
            "customer_name": "API Test Customer",
            "email": unique_email,
            "subject": "Payment failed",
            "description": "My payment failed during checkout."
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["message"] == "Ticket created successfully"
    assert data["category"] == "Billing"
    assert "ticket_id" in data


def test_invalid_chat_request():
    response = client.post(
        "/api/classify",
        json={
            "question": ""
        }
    )

    assert response.status_code == 422