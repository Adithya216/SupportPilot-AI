from app.rag import (
    load_knowledge_base,
    create_vector_store,
    search_knowledge_base
)

from app.llm import generate_answer


# Load company documents
documents = load_knowledge_base()

# Create FAISS vector store
vector_store = create_vector_store(documents)

# Customer question
question = "Can I request a refund within 7 days?"

# Retrieve relevant information
results = search_knowledge_base(
    question,
    vector_store,
    top_k=3
)

# Generate AI response
answer = generate_answer(question, results)

print("\nCUSTOMER QUESTION:")
print(question)

print("\nRETRIEVED COMPANY INFORMATION:")
for item in results:
    print(item["text"])

print("\nSUPPORTPILOT AI RESPONSE:")
print(answer)