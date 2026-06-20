import logging

from app.models.schemas import DocumentSegment, PageClassification

logger = logging.getLogger(__name__)


class DocumentSegmenter:
    def segment(self, classifications: list[PageClassification]) -> list[DocumentSegment]:
        if not classifications:
            return []

        segments: list[DocumentSegment] = []
        current_type = classifications[0].doc_type
        start_page = classifications[0].page_num
        end_page = classifications[0].page_num

        for classification in classifications[1:]:
            if classification.doc_type == current_type:
                end_page = classification.page_num
                continue

            segments.append(
                DocumentSegment(
                    doc_id=self._format_doc_id(len(segments) + 1),
                    doc_type=current_type,
                    start_page=start_page,
                    end_page=end_page,
                )
            )
            current_type = classification.doc_type
            start_page = classification.page_num
            end_page = classification.page_num

        segments.append(
            DocumentSegment(
                doc_id=self._format_doc_id(len(segments) + 1),
                doc_type=current_type,
                start_page=start_page,
                end_page=end_page,
            )
        )

        logger.info("Documents Segmented: %d", len(segments))
        return segments

    @staticmethod
    def _format_doc_id(sequence: int) -> str:
        return f"DOC{sequence:03d}"
