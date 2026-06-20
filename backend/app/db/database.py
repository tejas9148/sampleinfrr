from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.utils.config import PROJECT_ROOT, settings


class Base(DeclarativeBase):
    pass


db_path = settings.database_path.replace("sqlite:///", "")
if db_path.startswith("./"):
    db_path = db_path[2:]
absolute_db_url = f"sqlite:///{PROJECT_ROOT / db_path}"

engine = create_engine(
    absolute_db_url,
    connect_args={"check_same_thread": False},
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def init_db() -> None:
    from app.db import models as _models  # noqa: F401

    settings.resolve_path(settings.processed_dir)
    Base.metadata.create_all(bind=engine)


def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
