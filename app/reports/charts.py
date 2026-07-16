"""
Chart builder — creates score visualization charts.

Generates visual charts (bar charts, radar charts, etc.)
for embedding in PDF reports and dashboard displays.
"""

from __future__ import annotations

import logging
from typing import Any

logger = logging.getLogger(__name__)


class ChartBuilder:
    """Build score visualization charts for reports.

    Usage:
        builder = ChartBuilder()
        chart_bytes = builder.build_score_chart(scores=scores)
        chart_bytes = builder.build_breakdown_chart(breakdown=breakdown)
    """

    def build_score_chart(self, scores: dict[str, Any]) -> bytes:
        """Build an overall score visualization chart.

        Args:
            scores: Overall ATS score data.

        Returns:
            Raw bytes of the chart image (PNG).
        """
        raise NotImplementedError(
            "ChartBuilder.build_score_chart() is not yet implemented."
        )

    def build_breakdown_chart(self, breakdown: dict[str, Any]) -> bytes:
        """Build a category breakdown chart (e.g., radar/spider chart).

        Args:
            breakdown: Per-category score breakdown.

        Returns:
            Raw bytes of the chart image (PNG).
        """
        raise NotImplementedError(
            "ChartBuilder.build_breakdown_chart() is not yet implemented."
        )
