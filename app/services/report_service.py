"""
Report service — orchestrates report generation.

Coordinates between the API layer and the reports module.
Contains no report logic — delegates to ReportBuilder.
"""

from __future__ import annotations

import logging
from typing import Any

from app.reports.report_builder import ReportBuilder

logger = logging.getLogger(__name__)


class ReportService:
    """Orchestrate PDF report generation from analysis results.

    Usage:
        service = ReportService()
        pdf_bytes = service.generate_report(analysis_result=result)
    """

    def __init__(
        self,
        report_builder: ReportBuilder | None = None,
    ) -> None:
        self._report_builder = report_builder or ReportBuilder()

    def generate_report(
        self,
        analysis_result: dict[str, Any],
    ) -> bytes:
        """Generate a PDF report from analysis results.

        Args:
            analysis_result: Complete analysis output.

        Returns:
            Raw bytes of the generated PDF report.

        Raises:
            ReportGenerationException: If report generation fails.
        """
        logger.info("Generating report")
        return self._report_builder.build(analysis_result=analysis_result)
