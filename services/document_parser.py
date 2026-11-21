from io import BytesIO
from pathlib import Path
from zipfile import ZipFile, BadZipFile

import pymupdf
from docx import Document


MAX_FILE_SIZE = 10 * 1024 * 1024
MAX_PDF_PAGES = 100
MAX_TEXT_LENGTH = 100_000
MAX_DOCX_UNCOMPRESSED_SIZE = 50 * 1024 * 1024
MAX_DOCX_FILES = 2_000


def validate_file_size(file_bytes: bytes) -> None:
    if not file_bytes:
        raise ValueError("The uploaded file is empty.")

    if len(file_bytes) > MAX_FILE_SIZE:
        raise ValueError("The file exceeds the 10 MB size limit.")


def extract_text_from_pdf(file_bytes: bytes) -> str:
    if b"%PDF-" not in file_bytes[:1024]:
        raise ValueError("The uploaded file is not a valid PDF.")

    try:
        with pymupdf.open(
            stream=file_bytes,
            filetype="pdf",
        ) as pdf:
            if pdf.page_count > MAX_PDF_PAGES:
                raise ValueError(
                    "The PDF exceeds the 100-page limit."
                )

            pages = [
                page.get_text()
                for page in pdf
            ]

    except ValueError:
        raise
    except Exception as error:
        raise ValueError(
            "The PDF file is corrupted or cannot be read."
        ) from error

    return "\n".join(pages).strip()


def extract_text_from_docx(file_bytes: bytes) -> str:
    try:
        with ZipFile(BytesIO(file_bytes)) as archive:
            if len(archive.infolist()) > MAX_DOCX_FILES:
                raise ValueError(
                    "The DOCX archive contains too many files."
                )

            total_size = sum(
                item.file_size
                for item in archive.infolist()
            )

            if total_size > MAX_DOCX_UNCOMPRESSED_SIZE:
                raise ValueError(
                    "The uncompressed DOCX content exceeds 50 MB."
                )

            required_files = {
                "[Content_Types].xml",
                "word/document.xml",
            }

            if not required_files.issubset(archive.namelist()):
                raise ValueError("Invalid DOCX document structure.")

        document = Document(BytesIO(file_bytes))

    except ValueError:
        raise
    except (BadZipFile, Exception) as error:
        raise ValueError(
            "The DOCX file is corrupted or cannot be read."
        ) from error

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
    validate_file_size(file_bytes)

    extension = Path(filename).suffix.lower()

    if extension == ".pdf":
        text = extract_text_from_pdf(file_bytes)

    elif extension == ".docx":
        text = extract_text_from_docx(file_bytes)

    else:
        raise ValueError("Unsupported document format.")

    if not text:
        raise ValueError(
            "The document contains no extractable text."
        )

    if len(text) > MAX_TEXT_LENGTH:
        raise ValueError(
            "The extracted text exceeds the 100,000-character limit."
        )

    return text
