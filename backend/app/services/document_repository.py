import logging

from sqlalchemy.orm import Session

from app.db.models import DocumentRecord
from app.models.schemas import DocumentSegment

logger = logging.getLogger(__name__)


class DocumentRepository:
    def save_segments(self, db: Session, segments: list[DocumentSegment]) -> None:
        for segment in segments:
            db.add(
                DocumentRecord(
                    doc_id=segment.doc_id,
                    doc_type=segment.doc_type,
                    start_page=segment.start_page,
                    end_page=segment.end_page,
                )
            )
        db.commit()
        logger.info("Database Saved: %d document records", len(segments))
