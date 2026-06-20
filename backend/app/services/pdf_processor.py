import logging

import fitz

from app.models.schemas import PageText

logger = logging.getLogger(__name__)


class PDFProcessor:
    def extract_pages(self, pdf_path: str) -> list[PageText]:
        pages: list[PageText] = []

        with fitz.open(pdf_path) as document:
            for index in range(document.page_count):
                page = document.load_page(index)
                text = page.get_text("text") or ""
                pages.append(PageText(page_num=index + 1, text=text))

        logger.info("Extracted text from %d pages", len(pages))
        return pages
