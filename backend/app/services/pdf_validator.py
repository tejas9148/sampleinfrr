import logging
from pathlib import Path

import fitz

logger = logging.getLogger(__name__)

MAX_UPLOAD_SIZE_BYTES = 50 * 1024 * 1024


class PDFValidationError(Exception):
    pass


def validate_pdf_file(filename: str | None, content: bytes) -> int:
    """Validate uploaded PDF and return total page count."""
    if not filename or not filename.lower().endswith(".pdf"):
        raise PDFValidationError("Invalid PDF")

    if len(content) == 0 or len(content) > MAX_UPLOAD_SIZE_BYTES:
        raise PDFValidationError("Invalid PDF")

    try:
        with fitz.open(stream=content, filetype="pdf") as document:
            total_pages = document.page_count
            if total_pages < 1:
                raise PDFValidationError("Invalid PDF")
            return total_pages
    except PDFValidationError:
        raise
    except Exception:
        logger.exception("Failed to open PDF with PyMuPDF")
        raise PDFValidationError("Invalid PDF") from None


def save_pdf(content: bytes, filename: str, destination_dir: Path) -> Path:
    destination_dir.mkdir(parents=True, exist_ok=True)
    safe_name = Path(filename).name
    pdf_path = destination_dir / safe_name
    pdf_path.write_bytes(content)
    return pdf_path
