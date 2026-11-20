from io import BytesIO
from docx import Document
from services.document_parser import (
    extract_document_text,
    extract_text_from_docx,
)


def test_extract_text_from_docx():
    document = Document()
    document.add_paragraph("Service Agreement")
    document.add_paragraph("The Client shall pay for services.")

    buffer = BytesIO()
    document.save(buffer)

    text = extract_text_from_docx(buffer.getvalue())

    assert "Service Agreement" in text
    assert "The Client shall pay for services." in text


def test_extract_document_text_rejects_unsupported_format():
    try:
        extract_document_text("contract.txt", b"Some text")
    except ValueError as error:
        assert "Unsupported document format" in str(error)
    else:
        raise AssertionError("Expected ValueError")


def test_extract_document_text_rejects_empty_docx():
    document = Document()

    buffer = BytesIO()
    document.save(buffer)

    try:
        extract_document_text("empty.docx", buffer.getvalue())
    except ValueError as error:
        assert "no extractable text" in str(error)
    else:
        raise AssertionError("Expected ValueError")
