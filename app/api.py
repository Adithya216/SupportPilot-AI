from functools import lru_cache

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from app.chatbot import classify_query
from app.ticket_manager import (
    create_ticket,
    get_all_tickets
)
from app.order_manager import get_order_status
from app.rag import (
    load_knowledge_base,
    create_vector_store,
    search_knowledge_base
)
from app.llm import generate_answer


app = FastAPI(
    title="SupportPilot AI API",
    description="AI-powered customer support automation API",
    version="1.0.0"
)


# -----------------------------
# Request Models
# -----------------------------

class ChatRequest(BaseModel):
    question: str = Field(min_length=1)


class TicketRequest(BaseModel):
    customer_name: str = Field(min_length=1)
    email: str = Field(min_length=1)
    subject: str = Field(min_length=1)
    description: str = Field(min_length=1)


# -----------------------------
# Load RAG System
# -----------------------------

@lru_cache(maxsize=1)
def get_vector_store():
    documents = load_knowledge_base()

    if not documents:
        return None

    return create_vector_store(documents)


# -----------------------------
# Health Check
# -----------------------------

@app.get("/")
def home():
    return {
        "message": "Welcome to SupportPilot AI API",
        "status": "running"
    }


# -----------------------------
# Query Classification
# -----------------------------

@app.post("/api/classify")
def classify_customer_query(request: ChatRequest):

    category = classify_query(request.question)

    return {
        "question": request.question,
        "category": category
    }


# -----------------------------
# AI Customer Support
# -----------------------------

@app.post("/api/chat")
def customer_chat(request: ChatRequest):

    try:
        vector_store = get_vector_store()

        if vector_store is None:
            raise HTTPException(
                status_code=503,
                detail="Knowledge base is empty."
            )

        results = search_knowledge_base(
            request.question,
            vector_store,
            top_k=3
        )

        answer = generate_answer(
            request.question,
            results
        )

        return {
            "question": request.question,
            "category": classify_query(request.question),
            "answer": answer,
            "sources": [
                item["source"] for item in results
            ]
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"AI processing failed: {error}"
        )


# -----------------------------
# Create Support Ticket
# -----------------------------

@app.post("/api/tickets")
def create_customer_ticket(request: TicketRequest):

    try:
        category = classify_query(
            request.subject + " " + request.description
        )

        ticket_id = create_ticket(
            request.customer_name,
            request.email,
            request.subject,
            request.description,
            category
        )

        return {
            "message": "Ticket created successfully",
            "ticket_id": ticket_id,
            "category": category
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )


# -----------------------------
# Get All Tickets
# -----------------------------

@app.get("/api/tickets")
def list_customer_tickets():

    return {
        "tickets": get_all_tickets()
    }


# -----------------------------
# Order Tracking
# -----------------------------

@app.get("/api/orders/{order_id}")
def track_customer_order(
    order_id: str,
    email: str
):

    order = get_order_status(
        order_id,
        email
    )

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found."
        )

    return order