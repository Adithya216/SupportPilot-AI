# 🤖 SupportPilot AI
### Intelligent Customer Support Automation System

SupportPilot AI is an AI-powered customer support automation platform designed to help businesses handle customer queries, retrieve information from company documents, track orders and manage support tickets.

The project combines Generative AI, Retrieval-Augmented Generation (RAG) and workflow automation to deliver intelligent customer support.

---

## 🎯 Project Objectives

- Automate common customer support queries.
- Provide answers using company knowledge documents.
- Retrieve relevant information through RAG.
- Categorize customer queries intelligently.
- Create and manage support tickets.
- Support human escalation for complex issues.

## ✨ Planned Features

- 💬 AI-powered customer chatbot.
- 📄 Document-based question answering.
- 🔍 Semantic search using vector databases.
- 🎫 Customer support ticket management.
- 📦 Order status tracking.
- 🧠 Intelligent query classification.
- 👨‍💻 Human support escalation.
- 📊 Customer interaction history.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Streamlit | User interface |
| FastAPI | Backend API |
| LLM | AI-powered responses |
| RAG | Document-based question answering |
| FAISS | Vector similarity search |
| SQLite | Database management |
| PyPDF | PDF document processing |
| Pytest | Application testing |
| Git & GitHub | Version control |

## 📁 Project Structure

```text
SupportPilot-AI/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── chatbot.py
│   ├── document_processor.py
│   ├── ticket_manager.py
│   └── database.py
│
├── data/
│   └── knowledge_base/
│
├── tests/
│   └── test_app.py
│
├── screenshots/
│
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/Adithya216/SupportPilot-AI.git
```

### 2. Navigate to the project directory

```bash
cd SupportPilot-AI
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## 🚀 Application Status

**Current Status:** Initial Development

Features will be implemented, tested and documented progressively.

## 🔮 Future Enhancements

- Multi-language customer support.
- Advanced analytics dashboard.
- User authentication and authorization.
- Improved AI response evaluation.
- Integration with external business platforms.

## 👨‍💻 Developer

**Adithya Gudipati**

Computer Science Graduate | Python Developer | AI & Machine Learning Enthusiast

GitHub: [Adithya216](https://github.com/Adithya216)

---

⭐ If you find this project interesting, consider giving it a star!
## Application Screenshots

### AI Customer Support
![AI Chat](screenshots/02_ai_chat.png)

### Support Ticket Management
![Support Tickets](screenshots/03_ticket_management.png)

### Order Tracking
![Order Tracking](screenshots/04_order_tracking.png)

### API Documentation
![FastAPI Swagger](screenshots/05_api_documentation.png)

## Architecture

SupportPilot AI uses a modular architecture:

- Frontend: Streamlit
- Backend: FastAPI
- Programming Language: Python
- Database: SQLite
- Document Processing: PyPDF
- Vector Search: FAISS
- Embeddings: Sentence Transformers
- Local Language Model: Ollama
- Testing: Pytest

## Key Features

- AI-powered customer support
- Natural-language query classification
- PDF and TXT document processing
- Semantic document retrieval using FAISS
- Context-based AI response generation
- Customer support ticket management
- Customer order tracking
- REST API integration
- Automated testing

## Running the Application

### Install dependencies

```bash
pip install -r requirements.txt
```

### Initialize database

```bash
python -m app.database
```

### Start Streamlit

```bash
python -m streamlit run app/main.py
```

### Start FastAPI

```bash
python -m uvicorn app.api:app --reload
```

### Access API documentation

http://127.0.0.1:8000/docs

### Run automated tests

```bash
python -m pytest -v
```

## Project Status

Core application features have been implemented. Testing, documentation and further improvements are ongoing.

## Future Improvements

- User authentication and role-based access
- Persistent vector index storage
- Human support agent escalation
- Production database integration
- Improved AI response evaluation
- Deployment to a cloud platform