
from pathlib import Path
import hashlib

from hireflow_ai.rag.document_loader import load_document
from hireflow_ai.rag.text_chunker import chunk_text
from hireflow_ai.rag.pinecone_store import (
    create_index,
    get_index
)

DATA_DIR = Path("data/hr_policies")
NAMESPACE = "hr-policies"


def ingest_documents():

    create_index()
    index = get_index()

    documents = []

    supported_extensions = {".txt", ".pdf", ".docx"}

    for file_path in DATA_DIR.iterdir():

        if file_path.suffix.lower() not in supported_extensions:
            continue

        print(f"Processing: {file_path.name}")

        pages = load_document(file_path)

        chunk_number = 0

        for page_data in pages:

            chunks = chunk_text(page_data["text"])

            for chunk in chunks:

                chunk_number += 1

                unique_text = (
                    f"{file_path.name}-"
                    f"{page_data['page']}-"
                    f"{chunk_number}-"
                    f"{chunk}"
                )

                doc_id = hashlib.sha256(
                    unique_text.encode("utf-8")
                ).hexdigest()

                documents.append({
                    "_id": doc_id,
                    "text": chunk,
                    "source": file_path.name,
                    "page": page_data["page"] or 0,
                    "category": file_path.stem
                })

    if not documents:
        print("No HR policy documents found.")
        return

    index = get_index()

    # Integrated embedding: Pinecone creates embeddings
    # when these documents are upserted.
    for start in range(0, len(documents), 50):

        batch = documents[start:start + 50]

        index.documents.upsert(
            namespace=NAMESPACE,
            documents=batch
        )

        print(
            f"Uploaded {len(batch)} policy chunks"
        )

    print(f"Total chunks submitted: {len(documents)}")


if __name__ == "__main__":
    ingest_documents()
