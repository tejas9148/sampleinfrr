import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.documents import router as documents_router
from app.db.database import init_db

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)


@asynccontextmanager
async def lifespan(_app: FastAPI):
    init_db()
    yield


app = FastAPI(
    title="Mortgage Intelligence Copilot",
    description="Cross-document QA over 100+ page loan files — InfrX 2026 Problem A",
    version="0.2.0",
    lifespan=lifespan,
)

app.include_router(documents_router)


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok", "phase": "1-2-upload-classification"}
