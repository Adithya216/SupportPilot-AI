import streamlit as st

from app.database import initialize_database
from app.chatbot import classify_query
from app.ticket_manager import (
    create_ticket,
    get_all_tickets,
    update_ticket_status
)
from app.order_manager import get_order_status
from app.rag import (
    load_knowledge_base,
    create_vector_store,
    search_knowledge_base
)
from app.llm import generate_answer


# -----------------------------
# Application Configuration
# -----------------------------

st.set_page_config(
    page_title="SupportPilot AI",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 SupportPilot AI")
st.caption("Intelligent Customer Support Automation System")

initialize_database()


# -----------------------------
# Load Knowledge Base
# -----------------------------

@st.cache_resource
def get_vector_store():
    documents = load_knowledge_base()

    if not documents:
        return None

    return create_vector_store(documents)


# -----------------------------
# Navigation
# -----------------------------

tab1, tab2, tab3 = st.tabs([
    "AI Chat",
    "Support Tickets",
    "Order Tracking"
])


# -----------------------------
# AI Customer Support
# -----------------------------

with tab1:

    st.header("Customer Support Assistant")

    try:
        vector_store = get_vector_store()

    except Exception as error:
        vector_store = None
        st.error(f"Knowledge base loading failed: {error}")

    if vector_store is None:
        st.warning(
            "No knowledge base documents found. "
            "Add TXT or PDF files to data/knowledge_base."
        )

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    question = st.chat_input("Ask your question...")

    if question:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.write(question)

        with st.chat_message("assistant"):

            category = classify_query(question)

            st.caption(f"Query category: {category}")

            if vector_store is None:
                answer = (
                    "I cannot access the company knowledge base "
                    "at the moment. Please contact customer support."
                )
            else:
                try:
                    results = search_knowledge_base(
                        question,
                        vector_store,
                        top_k=3
                    )

                    answer = generate_answer(
                        question,
                        results
                    )

                    if results:
                        with st.expander("Retrieved company information"):
                            for item in results:
                                st.write(
                                    f"Source: {item['source']}"
                                )
                                st.write(item["text"])

                except Exception as error:
                    answer = (
                        "I encountered a problem while processing "
                        "your question. Please try again."
                    )
                    st.error(str(error))

            st.write(answer)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })


# -----------------------------
# Support Ticket Management
# -----------------------------

with tab2:

    st.header("Support Ticket Management")

    with st.form("ticket_form"):

        customer_name = st.text_input("Customer Name")
        email = st.text_input("Email Address")
        subject = st.text_input("Ticket Subject")
        description = st.text_area("Describe your problem")

        submitted = st.form_submit_button("Create Ticket")

        if submitted:

            category = classify_query(
                subject + " " + description
            )

            try:
                ticket_id = create_ticket(
                    customer_name,
                    email,
                    subject,
                    description,
                    category
                )

                st.success(
                    f"Ticket #{ticket_id} created successfully!"
                )

            except ValueError as error:
                st.error(str(error))

    st.divider()

    st.subheader("Existing Tickets")

    tickets = get_all_tickets()

    if tickets:

        st.dataframe(
            tickets,
            use_container_width=True
        )

        ticket_id = st.number_input(
            "Ticket ID to update",
            min_value=1,
            step=1
        )

        new_status = st.selectbox(
            "New Ticket Status",
            ["Open", "In Progress", "Resolved", "Closed"]
        )

        if st.button("Update Ticket"):

            updated = update_ticket_status(
                int(ticket_id),
                new_status
            )

            if updated:
                st.success("Ticket updated successfully!")
                st.rerun()
            else:
                st.error("Ticket not found.")

    else:
        st.info("No support tickets available yet.")


# -----------------------------
# Order Tracking
# -----------------------------

with tab3:

    st.header("Customer Order Tracking")

    order_id = st.text_input("Enter Order ID")

    customer_email = st.text_input(
        "Enter Registered Customer Email"
    )

    if st.button("Track Order"):

        if not order_id or not customer_email:
            st.warning("Please enter both order ID and email.")

        else:

            order = get_order_status(
                order_id,
                customer_email
            )

            if order:

                st.success("Order found!")

                st.write("**Product:**", order["product_name"])
                st.write("**Status:**", order["status"])

                st.write(
                    "**Estimated Delivery:**",
                    order["estimated_delivery"] or "Not available"
                )

            else:
                st.error(
                    "Order not found. Check your order ID and email."
                )


# -----------------------------
# Footer
# -----------------------------

st.divider()

st.caption(
    "SupportPilot AI | AI-Powered Customer Support System"
)