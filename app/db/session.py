"""
Database engine and session factory.

Automatically selects the correct driver based on DATABASE_URL:
  - PostgreSQL → psycopg2 (default)
  - SQLite    → built-in sqlite3

Provides get_db() as a FastAPI dependency that yields a session
and ensures cleanup on completion.
"""

import logging
from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from app.core.config import get_settings

logger = logging.getLogger(__name__)


def _build_engine():
    """Create and return the SQLAlchemy engine."""
    settings = get_settings()
    url = settings.DATABASE_URL

    # SQLite-specific connection args
    connect_args: dict = {}
    if url.startswith("sqlite"):
        connect_args["check_same_thread"] = False

    engine = create_engine(
        url,
        echo=settings.DEBUG,
        pool_pre_ping=True,
        connect_args=connect_args,
    )
    logger.info("Database engine created — url=%s", url.split("@")[-1])  # hide creds
    return engine


engine = _build_engine()

SessionLocal: sessionmaker[Session] = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False,
    expire_on_commit=False,
)


def get_db() -> Generator[Session, None, None]:
    """
    FastAPI dependency that provides a database session.

    Yields a session and ensures it is closed after the request.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
