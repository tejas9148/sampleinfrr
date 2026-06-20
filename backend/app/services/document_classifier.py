import logging

from app.models.schemas import PageClassification, PageText

logger = logging.getLogger(__name__)

MATCH_CONFIDENCE = 0.90
UNKNOWN_CONFIDENCE = 0.0

CLASSIFICATION_RULES: list[tuple[str, str]] = [
    ("Uniform Residential Loan Application", "URLA_1003"),
    ("Closing Disclosure", "Closing_Disclosure"),
    ("Loan Estimate", "Loan_Estimate"),
    ("Form W-2", "W2"),
    ("Pay Period", "Paystub"),
    ("Statement Period", "Bank_Statement"),
    ("Employment Verification", "Employment_Verification"),
]


class DocumentClassifier:
    def classify_page(self, page: PageText) -> PageClassification:
        text = page.text
        for keyword, doc_type in CLASSIFICATION_RULES:
            if keyword in text:
                return PageClassification(
                    page_num=page.page_num,
                    doc_type=doc_type,
                    confidence=MATCH_CONFIDENCE,
                )

        return PageClassification(
            page_num=page.page_num,
            doc_type="Unknown",
            confidence=UNKNOWN_CONFIDENCE,
        )

    def classify_pages(self, pages: list[PageText]) -> list[PageClassification]:
        results = [self.classify_page(page) for page in pages]
        logger.info("Pages Classified: %d", len(results))
        return results
