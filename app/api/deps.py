"""
Shared FastAPI dependencies.

Provides dependency-injection callables for use in endpoint signatures.
"""

from collections.abc import Generator

from sqlalchemy.orm import Session

from app.db.session import SessionLocal


def get_db_session() -> Generator[Session, None, None]:
    """
    Yield a database session for the duration of a request.

    Usage:
        @router.get("/items")
        def list_items(db: Session = Depends(get_db_session)):
            ...
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# TODO: Add authentication / authorization dependencies here.
