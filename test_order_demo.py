from app.database import initialize_database
from app.order_manager import (
    create_order,
    get_order_status,
    update_order_status
)


initialize_database()

# Create a sample order
try:
    create_order(
        order_id="ORD1001",
        customer_email="customer@gmail.com",
        product_name="Wireless Headphones",
        status="Shipped",
        estimated_delivery="2026-12-20"
    )
    print("Sample order created successfully.")

except Exception as error:
    print("Order creation:", error)


# Retrieve order information
order = get_order_status(
    "ORD1001",
    "customer@gmail.com"
)

print("\nORDER DETAILS:")

if order:
    for key, value in order.items():
        print(f"{key}: {value}")
else:
    print("Order not found.")


# Update order status
updated = update_order_status(
    "ORD1001",
    "Out for Delivery"
)

print("\nOrder updated:", updated)