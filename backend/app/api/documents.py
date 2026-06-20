import logging

from fastapi import APIRouter, Depends, File, UploadFile
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.schemas import (
    ProcessDocumentsResponse,
    UploadErrorResponse,
    UploadSuccessResponse,
)
from app.services.document_classifier import DocumentClassifier
from app.services.document_repository import DocumentRepository
from app.services.document_segmenter import DocumentSegmenter
from app.services.pdf_processor import PDFProcessor
from app.services.pdf_validator import PDFValidationError, save_pdf, validate_pdf_file
from app.utils.config import settings

logger = logging.getLogger(__name__)

router = APIRouter(tags=["documents"])

pdf_processor = PDFProcessor()
document_classifier = DocumentClassifier()
document_segmenter = DocumentSegmenter()
document_repository = DocumentRepository()


@router.post(
    "/upload",
    response_model=UploadSuccessResponse,
    responses={400: {"model": UploadErrorResponse}},
)
async def upload_pdf(pdf_file: UploadFile = File(...)):
    content = await pdf_file.read()

    try:
        total_pages = validate_pdf_file(pdf_file.filename, content)
    except PDFValidationError:
        return JSONResponse(
            status_code=400,
            content=UploadErrorResponse(message="Invalid PDF").model_dump(),
        )

    logger.info("PDF Uploaded: %s", pdf_file.filename)
    logger.info("Total Pages: %d", total_pages)

    return UploadSuccessResponse(
        filename=pdf_file.filename or "upload.pdf",
        total_pages=total_pages,
    )


@router.post("/documents/process", response_model=ProcessDocumentsResponse)
async def process_documents(
    pdf_file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    content = await pdf_file.read()

    try:
        total_pages = validate_pdf_file(pdf_file.filename, content)
    except PDFValidationError:
        return JSONResponse(
            status_code=400,
            content=UploadErrorResponse(message="Invalid PDF").model_dump(),
        )

    logger.info("PDF Uploaded: %s", pdf_file.filename)
    logger.info("Total Pages: %d", total_pages)

    raw_pdf_dir = settings.resolve_path(settings.raw_pdf_dir)
    pdf_path = save_pdf(content, pdf_file.filename or "upload.pdf", raw_pdf_dir)

    pages = pdf_processor.extract_pages(str(pdf_path))
    classifications = document_classifier.classify_pages(pages)
    segments = document_segmenter.segment(classifications)
    document_repository.save_segments(db, segments)

    return ProcessDocumentsResponse(
        total_pages=total_pages,
        total_documents=len(segments),
        documents=segments,
    )
