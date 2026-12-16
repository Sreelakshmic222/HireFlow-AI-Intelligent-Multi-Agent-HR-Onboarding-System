
from pathlib import Path

from pypdf import PdfReader
from docx import Document


def load_document(file_path):

    path = Path(file_path)
    extension = path.suffix.lower()

    if extension == ".txt":
        text = path.read_text(encoding="utf-8")

    elif extension == ".pdf":
        reader = PdfReader(str(path))

        pages = []

        for page_number, page in enumerate(reader.pages, start=1):
            page_text = page.extract_text() or ""

            if page_text.strip():
                pages.append({
                    "text": page_text,
                    "page": page_number
                })

        return pages

    elif extension == ".docx":
        document = Document(str(path))

        text = "\n".join(
            paragraph.text
            for paragraph in document.paragraphs
            if paragraph.text.strip()
        )

    else:
        raise ValueError(
            f"Unsupported document format: {extension}"
        )

    if not text.strip():
        return []

    return [{
        "text": text,
        "page": None
    }]
