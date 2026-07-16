"""
Application configuration using Pydantic Settings.

Loads settings from environment variables and .env file.
Provides a cached singleton via get_settings().
"""

from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


# Project root directory (two levels up from this file)
BASE_DIR = Path(__file__).resolve().parent.parent.parent


class Settings(BaseSettings):
    """Application settings loaded from environment variables / .env file."""

    model_config = SettingsConfigDict(
        env_file=str(BASE_DIR / ".env"),
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore",
    )

    # ── Application ──────────────────────────────────────────────
    APP_NAME: str = "ATS Scorer"
    APP_VERSION: str = "0.1.0"
    APP_DESCRIPTION: str = "AI-powered Resume Analyzer"
    DEBUG: bool = False

    # ── API ──────────────────────────────────────────────────────
    API_V1_PREFIX: str = "/api/v1"

    # ── Database ─────────────────────────────────────────────────
    # PostgreSQL default; falls back to SQLite when not provided.
    DATABASE_URL: str = f"sqlite:///{BASE_DIR / 'ats_scorer.db'}"

    # ── CORS ─────────────────────────────────────────────────────
    CORS_ORIGINS: list[str] = ["http://localhost:8501"]  # Streamlit default

    # ── Logging ──────────────────────────────────────────────────
    LOG_LEVEL: str = "INFO"
    LOG_FORMAT: str = "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"

    # ── Server ───────────────────────────────────────────────────
    HOST: str = "0.0.0.0"
    PORT: int = 8000


@lru_cache
def get_settings() -> Settings:
    """Return a cached Settings singleton."""
    return Settings()
