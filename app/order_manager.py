from app.database import get_connection


VALID_ORDER_STATUSES = [
    "Processing",
    "Shipped",
    "Out for Delivery",
    "Delivered",
    "Cancelled"
]


def create_order(
    order_id,
    customer_email,
    product_name,
    status="Processing",
    estimated_delivery=None
):
    if not all([order_id, customer_email, product_name]):
        raise ValueError("Required order details are missing.")

    if status not in VALID_ORDER_STATUSES:
        raise ValueError("Invalid order status.")

    connection = get_connection()

    try:
        connection.execute(
            """
            INSERT INTO orders (
                order_id,
                customer_email,
                product_name,
                status,
                estimated_delivery
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                order_id,
                customer_email,
                product_name,
                status,
                estimated_delivery
            )
        )

        connection.commit()

    finally:
        connection.close()

    return order_id


def get_order_status(order_id, customer_email):
    connection = get_connection()

    try:
        order = connection.execute(
            """
            SELECT * FROM orders
            WHERE order_id = ? AND customer_email = ?
            """,
            (order_id, customer_email)
        ).fetchone()

        return dict(order) if order else None

    finally:
        connection.close()


def update_order_status(order_id, status):
    if status not in VALID_ORDER_STATUSES:
        raise ValueError("Invalid order status.")

    connection = get_connection()

    try:
        cursor = connection.execute(
            """
            UPDATE orders
            SET status = ?
            WHERE order_id = ?
            """,
            (status, order_id)
        )

        connection.commit()

        return cursor.rowcount > 0

    finally:
        connection.close()