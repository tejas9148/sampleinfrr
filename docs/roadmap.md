# Development Roadmap

Phased build plan for **Mortgage Intelligence Copilot** — InfrX 2026 Problem A: Cross-Document QA over a 100+ Page Loan File.

```mermaid
flowchart LR
    P0[Phase0_Setup] --> P2[Phase2_Classification]
    P2 --> P3[Phase3_Extraction]
    P3 --> P5[Phase5_QA]
    P5 --> FE[Frontend_Integration]
    FE --> Demo[Demo_Preparation]
```

---

## Phase 0 — Setup & Dataset Recon

**Status:** Current phase

### Goals

- Scaffold project structure for FastAPI + React + ChromaDB + SQLite
- Define expected document types and evaluation questions
- Establish dependency and environment configuration
- Prepare data directories for loan PDF ingestion

### Deliverables

- [x] Monorepo folder structure (`backend/`, `frontend/`, `data/`, `docs/`, `tests/`)
- [x] `requirements.txt` with pinned dependencies (project root)
- [x] `.env` with all environment variables (project root)
- [x] Root `.gitignore`, `README.md`
- [x] `docs/document_types.md`, `docs/sample_questions.md`, `docs/roadmap.md`
- [x] Stub `backend/app/main.py` with `/health` endpoint

### Key Files

| File | Purpose |
|------|---------|
| `requirements.txt` | Python dependencies (project root) |
| `.env` | Environment configuration (project root) |
| `docs/document_types.md` | Mortgage document reference |
| `docs/sample_questions.md` | Eval question bank |

### Success Criteria

- `uvicorn app.main:app --reload` starts without error from `backend/`
- `/health` returns `{"status": "ok", "phase": "0-setup"}`
- Sample loan PDF placed in `data/raw_pdfs/` and manually reviewed against `document_types.md`

### Dependencies

None — greenfield setup.

---

## Phase 2 — Document Classification

### Goals

- Split the merged loan PDF into logical page ranges by document type
- Label each page or page range with one of the nine expected document types
- Persist classification results in SQLite for downstream extraction and citation

### Deliverables

- PDF page extraction service (PyMuPDF)
- Classification pipeline (heuristic rules + LLM fallback via Gemini)
- SQLite schema: `documents`, `pages`, `page_classifications`
- API endpoint: `POST /api/v1/ingest` — upload PDF, return document map
- CLI or notebook for manual classification review

### Key Files to Create

| File | Purpose |
|------|---------|
| `backend/app/services/pdf_service.py` | Page text and image extraction |
| `backend/app/services/classification_service.py` | Document type labeling |
| `backend/app/models/document.py` | Pydantic schemas for documents/pages |
| `backend/app/db/schema.py` | SQLAlchemy models |
| `backend/app/api/ingest.py` | Upload and classification routes |

### Success Criteria

- Given a 100+ page loan PDF, produce a page-range map covering ≥ 90% of pages
- Correctly identify URLA 1003, W2, Paystub, Bank Statement, CD, LE at ≥ 80% accuracy on manual spot-check
- Each classified range stored with start page, end page, document type, confidence score

### Dependencies

Phase 0 complete; sample loan PDF in `data/raw_pdfs/`.

---

## Phase 3 — Field Extraction

### Goals

- Extract structured fields from each classified document type
- Store extracted values in SQLite with source page references
- Enable field-level lookup without full RAG for direct questions

### Deliverables

- Per-document-type extraction schemas (JSON field definitions)
- Extraction service using Gemini with structured output
- SQLite schema: `extracted_fields` (document_id, field_name, value, page, confidence)
- API endpoint: `GET /api/v1/documents/{id}/fields`
- Validation rules for common field formats (currency, dates, SSN patterns)

### Key Files to Create

| File | Purpose |
|------|---------|
| `backend/app/services/extraction_service.py` | LLM-based field extraction |
| `backend/app/models/fields.py` | Field schemas per document type |
| `backend/app/utils/validators.py` | Format validation helpers |
| `backend/app/api/documents.py` | Document and field query routes |

### Success Criteria

- Extract ≥ 10 key fields per document type from `document_types.md`
- Each extracted field linked to a source page number
- W2 Box 1, URLA income, CD loan amount extractable on sample file

### Dependencies

Phase 2 classification map available for each page range.

---

## Phase 5 — Question Answering

### Goals

- Answer natural-language questions over the full loan file
- Support all six question categories in `sample_questions.md`
- Return answers with page-level citations
- Handle unanswerable questions without hallucination

### Deliverables

- Chunking and embedding pipeline (Sentence Transformers → ChromaDB)
- RAG retrieval service with metadata filters (document type, page)
- QA orchestration: route question type → retrieval strategy → Gemini synthesis
- Cross-document validation logic comparing extracted fields
- API endpoint: `POST /api/v1/ask` — question in, answer + citations out
- Eval script against `sample_questions.md`

### Key Files to Create

| File | Purpose |
|------|---------|
| `backend/app/services/embedding_service.py` | Chunk, embed, store in ChromaDB |
| `backend/app/services/retrieval_service.py` | Semantic + metadata search |
| `backend/app/services/qa_service.py` | Question routing and answer synthesis |
| `backend/app/services/validation_service.py` | Cross-doc comparison logic |
| `backend/app/api/qa.py` | Ask endpoint |
| `tests/test_qa.py` | Eval against sample questions |

### Success Criteria

- ≥ 80% accuracy on Direct Lookup and Counting questions (sample set)
- Cross-document validation questions return boolean + explanation + multi-page citations
- Unanswerable questions explicitly state information is not in the file
- Every answerable response includes ≥ 1 page citation

### Dependencies

Phase 3 extracted fields; ChromaDB collection populated from classified pages.

---

## Frontend Integration

### Goals

- Build React UI for uploading loan files and asking questions
- Display answers with clickable page citations
- Show PDF viewer with highlight on cited pages

### Deliverables

- Vite + React + TypeScript app scaffold (`frontend/`)
- Chat panel connected to `POST /api/v1/ask`
- PDF viewer component (e.g., `react-pdf`) with page navigation
- Citation chips linking answer spans to PDF pages
- Upload flow connected to `POST /api/v1/ingest`
- Document map sidebar showing classified page ranges

### Key Files to Create

| File | Purpose |
|------|---------|
| `frontend/vite.config.ts` | Dev server and API proxy |
| `frontend/src/App.tsx` | Main layout |
| `frontend/src/components/ChatPanel.tsx` | Q&A interface |
| `frontend/src/components/PdfViewer.tsx` | PDF display with highlights |
| `frontend/src/components/DocumentMap.tsx` | Classification sidebar |
| `frontend/src/api/client.ts` | Backend API wrapper |

### Success Criteria

- End-to-end demo: upload PDF → ask question → see answer with citation → click citation → PDF scrolls to page
- UI usable on 1280px+ viewport without horizontal scroll
- Loading and error states handled for API calls

### Dependencies

Phase 5 QA API stable and documented at `/docs`.

---

## Demo Preparation

### Goals

- Prepare a polished hackathon demo with a known loan file and scripted questions
- Measure system performance against the full eval question bank
- Document known limitations and fallback talking points

### Deliverables

- Curated demo loan PDF (anonymized) in `data/raw_pdfs/`
- Demo script: 5-minute walkthrough with 8–10 highlight questions
- Eval report: accuracy by question category
- `docs/demo_script.md` — speaker notes and expected outputs
- `docs/known_limitations.md` — honest scope boundaries
- Optional: recorded demo video or slide deck

### Key Files to Create

| File | Purpose |
|------|---------|
| `docs/demo_script.md` | Step-by-step demo narrative |
| `docs/known_limitations.md` | Scope and failure modes |
| `tests/eval_run.py` | Batch eval against sample_questions.md |

### Success Criteria

- Demo completes in ≤ 5 minutes without manual backend intervention
- At least one Direct Lookup, one Cross-document Validation, and one Unanswerable question demonstrated live
- Eval report shows category-level accuracy for judge review

### Dependencies

Frontend Integration complete; all backend phases stable on demo loan file.

---

## Timeline Suggestion (Hackathon)

| Day | Focus |
|-----|-------|
| Day 1 | Phase 0 (done) + Phase 2 classification on sample PDF |
| Day 2 | Phase 3 extraction + begin Phase 5 embedding/RAG |
| Day 3 | Phase 5 QA + eval against sample questions |
| Day 4 | Frontend Integration |
| Day 5 | Demo Preparation + polish |

Adjust based on team size and dataset availability.
