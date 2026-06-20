import fitz
import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.services.document_classifier import DocumentClassifier
from app.services.document_segmenter import DocumentSegmenter
from app.models.schemas import PageClassification, PageText


client = TestClient(app)


def _make_pdf(texts: list[str]) -> bytes:
    document = fitz.open()
    for text in texts:
        page = document.new_page()
        page.insert_text((72, 72), text)
    content = document.tobytes()
    document.close()
    return content


def test_upload_success():
    pdf_bytes = _make_pdf(["Uniform Residential Loan Application\nBorrower info"])
    response = client.post(
        "/upload",
        files={"pdf_file": ("loan.pdf", pdf_bytes, "application/pdf")},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "success"
    assert data["filename"] == "loan.pdf"
    assert data["total_pages"] == 1


def test_upload_invalid_extension():
    response = client.post(
        "/upload",
        files={"pdf_file": ("loan.txt", b"not a pdf", "text/plain")},
    )
    assert response.status_code == 400
    assert response.json() == {"status": "error", "message": "Invalid PDF"}


def test_classifier_keywords():
    classifier = DocumentClassifier()
    result = classifier.classify_page(PageText(page_num=1, text="Form W-2 Wage and Tax Statement"))
    assert result.doc_type == "W2"
    assert result.confidence == 0.90


def test_segmenter_groups_consecutive_pages():
    segmenter = DocumentSegmenter()
    classifications = [
        PageClassification(page_num=1, doc_type="W2", confidence=0.90),
        PageClassification(page_num=2, doc_type="W2", confidence=0.90),
        PageClassification(page_num=3, doc_type="Bank_Statement", confidence=0.90),
    ]
    segments = segmenter.segment(classifications)
    assert len(segments) == 2
    assert segments[0].doc_id == "DOC001"
    assert segments[0].doc_type == "W2"
    assert segments[0].start_page == 1
    assert segments[0].end_page == 2
    assert segments[1].doc_id == "DOC002"
    assert segments[1].doc_type == "Bank_Statement"
    assert segments[1].start_page == 3
    assert segments[1].end_page == 3


def test_process_documents_workflow():
    pdf_bytes = _make_pdf(
        [
            "Form W-2\nEmployee wages",
            "Form W-2\nEmployee wages page 2",
            "Statement Period\nBank account summary",
        ]
    )
    response = client.post(
        "/documents/process",
        files={"pdf_file": ("loan.pdf", pdf_bytes, "application/pdf")},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["total_pages"] == 3
    assert data["total_documents"] == 2
    assert data["documents"][0]["doc_type"] == "W2"
    assert data["documents"][0]["start_page"] == 1
    assert data["documents"][0]["end_page"] == 2
