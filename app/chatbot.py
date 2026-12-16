CATEGORY_KEYWORDS = {
    "Technical Issue": [
        "error", "bug", "crash", "not working",
        "technical", "slow", "failed to load"
    ],

    "Billing": [
        "payment", "refund", "invoice", "billing",
        "charged", "transaction", "subscription",
        "return", "returned", "exchange"
    ],

    "Order Related": [
        "order", "delivery", "shipping",
        "tracking", "package", "shipment"
    ],

    "Account": [
        "login", "log in", "password", "account",
        "sign in", "authentication", "register"
    ]
}


def classify_query(message):
    if not message or not message.strip():
        return "General"

    message = message.lower()

    scores = {}

    for category, keywords in CATEGORY_KEYWORDS.items():
        scores[category] = sum(
            1 for keyword in keywords
            if keyword in message
        )

    best_category = max(scores, key=scores.get)

    if scores[best_category] == 0:
        return "General"

    return best_category