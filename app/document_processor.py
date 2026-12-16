from pathlib import Path
from pypdf import PdfReader


def extract_text_from_pdf(file_path):
    """
    Extract text from a PDF document.
    """

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(
            f"PDF file not found: {file_path}"
        )

    if file_path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported.")

    reader = PdfReader(str(file_path))

    extracted_text = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text()

        if text:
            extracted_text.append(text)

    full_text = "\n".join(extracted_text).strip()

    if not full_text:
        raise ValueError(
            "No readable text found in the PDF."
        )

    return full_text


def chunk_text(text, chunk_size=500, overlap=50):
    """
    Split document text into smaller overlapping chunks.
    """

    if not text or not text.strip():
        return []

    if chunk_size <= 0:
        raise ValueError("Chunk size must be positive.")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError(
            "Overlap must be non-negative and smaller than chunk size."
        )

    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


def process_pdf(file_path):
    """
    Extract PDF text and divide it into chunks.
    """

    text = extract_text_from_pdf(file_path)

    chunks = chunk_text(text)

    return {
        "filename": Path(file_path).name,
        "total_characters": len(text),
        "total_chunks": len(chunks),
        "chunks": chunks
    }