"""
Aggregated API v1 router.

Includes all endpoint routers under the /api/v1 prefix.
New endpoint modules should be registered here.
"""

from fastapi import APIRouter

from app.api.v1.endpoints import analyze, health, report

router = APIRouter()

router.include_router(
    health.router,
    prefix="/health",
    tags=["Health"],
)

router.include_router(
    analyze.router,
    prefix="/analyze",
    tags=["Analysis"],
)

router.include_router(
    report.router,
    prefix="/report",
    tags=["Reports"],
)
