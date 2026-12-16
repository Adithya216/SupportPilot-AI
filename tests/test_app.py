from app.database import initialize_database
from app.document_processor import chunk_text
from app.rag import load_knowledge_base
from app.ticket_manager import (
    create_ticket,
    get_all_tickets,
    get_ticket,
    update_ticket_status
)

from app.chatbot import classify_query

def test_ticket_creation():
    initialize_database()

    ticket_id = create_ticket(
        "Test Customer",
        "test@example.com",
        "Login Problem",
        "Unable to log into my account",
        "Technical Issue"
    )

    assert ticket_id > 0

    ticket = get_ticket(ticket_id)

    assert ticket["customer_name"] == "Test Customer"
    assert ticket["status"] == "Open"


def test_ticket_status_update():
    initialize_database()

    ticket_id = create_ticket(
        "Test User",
        "user@example.com",
        "Payment Issue",
        "Payment failed",
        "Billing"
    )

    result = update_ticket_status(ticket_id, "Resolved")

    assert result is True
    assert get_ticket(ticket_id)["status"] == "Resolved"
    


def test_billing_classification():
    assert classify_query(
        "My payment failed"
    ) == "Billing"


def test_account_classification():
    assert classify_query(
        "I cannot login to my account"
    ) == "Account"


def test_order_classification():
    assert classify_query(
        "Where is my order?"
    ) == "Order Related"


def test_technical_classification():
    assert classify_query(
        "The application keeps crashing"
    ) == "Technical Issue"


def test_general_classification():
    assert classify_query(
        "I need some information"
    ) == "General"

def test_text_chunking():
    text = "A" * 1200

    chunks = chunk_text(
        text,
        chunk_size=500,
        overlap=50
    )

    assert len(chunks) == 3


def test_empty_text():
    assert chunk_text("") == []


def test_invalid_chunk_size():
    import pytest

    with pytest.raises(ValueError):
        chunk_text("Sample text", chunk_size=0)  

def test_load_knowledge_base(tmp_path):
    policy_file = tmp_path / "company_policy.txt"

    policy_file.write_text(
        "Customers can request refunds within 7 days.",
        encoding="utf-8"
    )

    documents = load_knowledge_base(tmp_path)

    assert len(documents) > 0
    assert documents[0]["source"] == "company_policy.txt"
    assert "refunds" in documents[0]["text"]


def test_empty_knowledge_base(tmp_path):
    documents = load_knowledge_base(tmp_path)

    assert documents == []          