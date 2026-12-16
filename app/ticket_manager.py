from app.database import get_connection

VALID_STATUSES = ["Open", "In Progress", "Resolved", "Closed"]

VALID_CATEGORIES = [
    "Technical Issue",
    "Billing",
    "Order Related",
    "Account",
    "General"
]


def create_ticket(customer_name, email, subject, description, category="General"):
    if not all([customer_name, email, subject, description]):
        raise ValueError("All fields are required.")

    if category not in VALID_CATEGORIES:
        category = "General"

    connection = get_connection()

    cursor = connection.execute(
        """
        INSERT INTO tickets
        (customer_name, email, subject, description, category)
        VALUES (?, ?, ?, ?, ?)
        """,
        (customer_name, email, subject, description, category)
    )

    ticket_id = cursor.lastrowid

    connection.commit()
    connection.close()

    return ticket_id


def get_all_tickets():
    connection = get_connection()

    tickets = connection.execute(
        "SELECT * FROM tickets ORDER BY created_at DESC"
    ).fetchall()

    connection.close()

    return [dict(ticket) for ticket in tickets]


def get_ticket(ticket_id):
    connection = get_connection()

    ticket = connection.execute(
        "SELECT * FROM tickets WHERE id = ?",
        (ticket_id,)
    ).fetchone()

    connection.close()

    return dict(ticket) if ticket else None


def update_ticket_status(ticket_id, status):
    if status not in VALID_STATUSES:
        raise ValueError("Invalid ticket status.")

    connection = get_connection()

    cursor = connection.execute(
        "UPDATE tickets SET status = ? WHERE id = ?",
        (status, ticket_id)
    )

    connection.commit()
    updated = cursor.rowcount > 0

    connection.close()

    return updated


def delete_ticket(ticket_id):
    connection = get_connection()

    cursor = connection.execute(
        "DELETE FROM tickets WHERE id = ?",
        (ticket_id,)
    )

    connection.commit()
    deleted = cursor.rowcount > 0

    connection.close()

    return deleted