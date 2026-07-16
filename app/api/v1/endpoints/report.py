"""
Report download endpoints.

Thin API layer — validates input, calls services, returns response.
No business logic here.
"""

from __future__ import annotations

import logging

from fastapi import APIRouter

logger = logging.getLogger(__name__)
router = APIRouter()


# ── Future Endpoints ────────────────────────────────────────────────────────
#
# POST /report
#   - Accept analysis results
#   - Call ReportService to generate PDF report
#   - Return PDF file as a downloadable response
#
# ─────────────────────────────────────────────────────────────────────────────
