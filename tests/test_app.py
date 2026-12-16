from app.database import initialize_database
from app.ticket_manager import (
    create_ticket,
    get_all_tickets,
    get_ticket,
    update_ticket_status
)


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