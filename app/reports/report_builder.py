"""
Report builder — orchestrates the full report generation pipeline.

Coordinates chart generation and PDF assembly to produce
a complete analysis report.
"""

from __future__ import annotations

import logging
from typing import Any

from app.reports.charts import ChartBuilder
from app.reports.pdf_generator import PDFReportGenerator

logger = logging.getLogger(__name__)


class ReportBuilder:
    """Orchestrate the complete report generation pipeline.

    Coordinates between ChartBuilder and PDFReportGenerator
    to produce a final downloadable PDF report.

    Usage:
        builder = ReportBuilder()
        pdf_bytes = builder.build(analysis_result=result)
    """

    def __init__(
        self,
        chart_builder: ChartBuilder | None = None,
        pdf_generator: PDFReportGenerator | None = None,
    ) -> None:
        self._chart_builder = chart_builder or ChartBuilder()
        self._pdf_generator = pdf_generator or PDFReportGenerator()

    def build(self, analysis_result: dict[str, Any]) -> bytes:
        """Build a complete PDF report from analysis results.

        Args:
            analysis_result: Full analysis output including scores,
                            suggestions, and metadata.

        Returns:
            Raw bytes of the generated PDF report.

        Raises:
            app.core.exceptions.ReportGenerationException: If report generation fails.
        """
        raise NotImplementedError(
            "ReportBuilder.build() is not yet implemented."
        )
