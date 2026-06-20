from pydantic import BaseModel, Field


class UploadSuccessResponse(BaseModel):
    status: str = "success"
    filename: str
    total_pages: int


class UploadErrorResponse(BaseModel):
    status: str = "error"
    message: str


class PageText(BaseModel):
    page_num: int
    text: str


class PageClassification(BaseModel):
    page_num: int
    doc_type: str
    confidence: float = Field(ge=0.0, le=1.0)


class DocumentSegment(BaseModel):
    doc_id: str
    doc_type: str
    start_page: int
    end_page: int


class ProcessDocumentsResponse(BaseModel):
    total_pages: int
    total_documents: int
    documents: list[DocumentSegment]
