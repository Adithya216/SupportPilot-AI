from pathlib import Path

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

from app.document_processor import (
    extract_text_from_pdf,
    chunk_text
)


MODEL_NAME = "all-MiniLM-L6-v2"


def load_knowledge_base(directory="data/knowledge_base"):
    """
    Load TXT and PDF documents from the knowledge base.
    """

    directory = Path(directory)

    if not directory.exists():
        raise FileNotFoundError(
            f"Knowledge base directory not found: {directory}"
        )

    documents = []

    for file_path in sorted(directory.iterdir()):

        if file_path.suffix.lower() == ".txt":
            text = file_path.read_text(encoding="utf-8")

        elif file_path.suffix.lower() == ".pdf":
            text = extract_text_from_pdf(file_path)

        else:
            continue

        chunks = chunk_text(text)

        for chunk in chunks:
            documents.append({
                "source": file_path.name,
                "text": chunk
            })

    return documents


def create_vector_store(documents):
    """
    Convert document chunks into embeddings
    and create a FAISS vector index.
    """

    if not documents:
        raise ValueError("No documents available for indexing.")

    model = SentenceTransformer(MODEL_NAME)

    texts = [document["text"] for document in documents]

    embeddings = model.encode(
        texts,
        convert_to_numpy=True
    )

    embeddings = np.asarray(
        embeddings,
        dtype=np.float32
    )

    index = faiss.IndexFlatL2(embeddings.shape[1])

    index.add(embeddings)

    return {
        "index": index,
        "model": model,
        "documents": documents
    }


def search_knowledge_base(query, vector_store, top_k=3):
    """
    Search the knowledge base for relevant information.
    """

    if not query or not query.strip():
        return []

    if top_k <= 0:
        raise ValueError("top_k must be positive.")

    model = vector_store["model"]
    index = vector_store["index"]
    documents = vector_store["documents"]

    query_embedding = model.encode(
        [query],
        convert_to_numpy=True
    )

    query_embedding = np.asarray(
        query_embedding,
        dtype=np.float32
    )

    result_count = min(top_k, len(documents))

    distances, indices = index.search(
        query_embedding,
        result_count
    )

    results = []

    for distance, position in zip(
        distances[0],
        indices[0]
    ):

        if position == -1:
            continue

        results.append({
            "source": documents[position]["source"],
            "text": documents[position]["text"],
            "distance": float(distance)
        })

    return results