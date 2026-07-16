"""
Health check endpoint.

Provides a quick way to verify the application is operational.
"""

import logging

from fastapi import APIRouter

from app.core.config import get_settings
from app.schemas.health import HealthResponse

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get(
    "",
    response_model=HealthResponse,
    summary="Health Check",
    description="Returns application status and version.",
)
def health_check() -> HealthResponse:
    """Check application health."""
    settings = get_settings()

    return HealthResponse(
        status="ok",
        version=settings.APP_VERSION,
    )
