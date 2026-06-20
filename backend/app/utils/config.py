from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_ROOT = Path(__file__).resolve().parents[3]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=str(PROJECT_ROOT / ".env"),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "Mortgage Intelligence Copilot"
    debug: bool = True
    database_url: str = "sqlite:///./data/processed/mortgage_copilot.db"
    raw_pdf_dir: str = "data/raw_pdfs"
    processed_dir: str = "data/processed"
    max_upload_size_mb: int = 50

    @property
    def database_path(self) -> str:
        url = self.database_url
        if url.startswith("sqlite+aiosqlite:///"):
            return url.replace("sqlite+aiosqlite:///", "sqlite:///")
        return url

    def resolve_path(self, relative: str) -> Path:
        path = PROJECT_ROOT / relative
        path.mkdir(parents=True, exist_ok=True)
        return path


settings = Settings()
