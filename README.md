# Mortgage Intelligence Copilot

Cross-document question answering over 100+ page mortgage loan files — built for **InfrX 2026 Problem A**.

Mortgage Intelligence Copilot ingests large loan PDF bundles, classifies individual documents, extracts structured fields, and answers natural-language questions with **page-level citations**. It supports direct lookup, counting, aggregation, cross-document validation, duplicate resolution, and honest handling of unanswerable questions.

## Architecture

| Layer | Technology | Role |
|-------|------------|------|
| API | FastAPI | REST endpoints for upload, ingestion, and QA |
| Frontend | React + Vite | Chat UI, PDF viewer, citation highlights |
| Vector store | ChromaDB | Semantic search over document chunks |
| Metadata | SQLite | Document registry, page maps, extracted fields |
| Embeddings | Sentence Transformers | Local vector embeddings |
| LLM | Google Gemini | Reasoning, validation, and answer synthesis |

## Project Structure

```
infrrd/
├── backend/          # FastAPI application
│   └── app/
│       ├── api/      # Route handlers
│       ├── services/ # Business logic (ingestion, RAG, QA)
│       ├── models/   # Pydantic schemas
│       ├── db/       # SQLite models and session
│       └── utils/    # Shared helpers
├── frontend/         # React UI (Phase: Frontend Integration)
├── data/
│   ├── raw_pdfs/     # Source loan files (not committed)
│   ├── processed/    # Parsed artifacts and SQLite DB
│   └── embeddings/   # ChromaDB persistence
├── docs/             # Planning and dataset recon docs
├── tests/            # Backend test suite
├── requirements.txt  # Python dependencies (project root)
└── .env              # Environment config (project root, gitignored)
```

## Prerequisites

- Python 3.11+
- Node.js 20+ (for frontend, later phases)
- [Google Gemini API key](https://aistudio.google.com/apikey)

## Quick Start (Backend)

```bash
# From project root

# Create and activate virtual environment
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # macOS / Linux

# Install dependencies
pip install -r requirements.txt

# Configure environment — edit .env at project root and set GEMINI_API_KEY

# Run development server (from backend/)
cd backend
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Verify the server is running:

```bash
curl http://localhost:8000/health
# {"status":"ok","phase":"0-setup"}
```

API docs: [http://localhost:8000/docs](http://localhost:8000/docs)

## Data Layout

Place loan PDF files in `data/raw_pdfs/`. Processed output and the SQLite database are written to `data/processed/`. Vector embeddings are stored in `data/embeddings/`. These directories are gitignored except for `.gitkeep` placeholders.

## Documentation

- [Document Types](docs/document_types.md) — Expected mortgage documents and key fields
- [Sample Questions](docs/sample_questions.md) — Evaluation question bank by category
- [Development Roadmap](docs/roadmap.md) — Phased build plan

## Current Phase

**Phase 0 — Setup & Dataset Recon**

This repository currently contains project scaffolding, dependency files, and planning documentation only. Ingestion, classification, extraction, and QA pipelines are implemented in later phases.

## License

Hackathon project — InfrX 2026.
