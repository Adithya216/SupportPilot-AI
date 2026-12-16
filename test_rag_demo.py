from app.rag import (
    load_knowledge_base,
    create_vector_store,
    search_knowledge_base
)

documents = load_knowledge_base()

vector_store = create_vector_store(documents)

question = "Can I get a refund within seven days?"

results = search_knowledge_base(
    question,
    vector_store,
    top_k=3
)

print("\nCustomer Question:")
print(question)

print("\nRetrieved Information:")

for result in results:
    print("Source:", result["source"])
    print("Content:", result["text"])
    print("Distance:", result["distance"])
    print("------------------------")