
from io import BytesIO

import pymupdf
from docx import Document


def extract_text_from_pdf(file_bytes: bytes) -> str:
    """Extract text from a PDF document."""

    with pymupdf.open(
        stream=file_bytes,
        filetype="pdf",
    ) as pdf:
        pages = [
            page.get_text()
            for page in pdf
        ]

    return "\n".join(pages).strip()


def extract_text_from_docx(file_bytes: bytes) -> str:
    """Extract text from a DOCX document."""

    document = Document(BytesIO(file_bytes))

    paragraphs = [
        paragraph.text
        for paragraph in document.paragraphs
        if paragraph.text.strip()
    ]

    return "\n".join(paragraphs).strip()


def extract_document_text(
    filename: str,
    file_bytes: bytes,
) -> str:
    """Extract text based on the document extension."""

    extension = filename.lower().split(".")[-1]

    if extension == "pdf":
        text = extract_text_from_pdf(file_bytes)

    elif extension == "docx":
        text = extract_text_from_docx(file_bytes)

    else:
        raise ValueError("Unsupported document format.")

    if not text:
        raise ValueError(
            "The document contains no extractable text."
        )

    return text
