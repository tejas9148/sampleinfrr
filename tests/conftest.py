import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "backend"))

import pytest
from app.db.database import init_db


@pytest.fixture(scope="session", autouse=True)
def setup_database():
    init_db()
