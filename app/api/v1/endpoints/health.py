"""
Health check endpoint.

Provides a quick way to verify the application and database are operational.
"""

import logging

from fastapi import APIRouter, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.api.deps import get_db_session
from app.core.config import get_settings
from app.schemas.health import HealthResponse

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get(
    "",
    response_model=HealthResponse,
    summary="Health Check",
    description="Returns application status and database connectivity.",
)
def health_check(db: Session = Depends(get_db_session)) -> HealthResponse:
    """Check application health and database connectivity."""
    settings = get_settings()

    # Verify database connectivity
    db_status = "healthy"
    try:
        db.execute(text("SELECT 1"))
    except Exception:
        logger.exception("Database health check failed")
        db_status = "unhealthy"

    return HealthResponse(
        status="ok",
        version=settings.APP_VERSION,
        database=db_status,
    )
