"""
Career advisor — provides AI-powered career guidance.

Uses the LLM client to generate career advice
based on resume content and analysis results.
"""

from __future__ import annotations

import logging
from typing import Any

from app.ai.llm import LLMClient

logger = logging.getLogger(__name__)


class CareerAdvisor:
    """Generate AI-powered career advice based on resume analysis.

    Uses dependency injection to receive the LLM client,
    making it testable and provider-agnostic.

    Usage:
        advisor = CareerAdvisor(llm_client=client)
        advice = advisor.advise(parsed_resume=data)
    """

    def __init__(self, llm_client: LLMClient) -> None:
        self._llm_client = llm_client

    def advise(
        self,
        parsed_resume: dict[str, Any],
    ) -> dict[str, Any]:
        """Generate career advice based on a resume.

        Args:
            parsed_resume: Parsed resume content.

        Returns:
            Dictionary with career advice and recommendations.

        Raises:
            app.core.exceptions.AIServiceException: If the AI service fails.
        """
        raise NotImplementedError(
            "CareerAdvisor.advise() is not yet implemented."
        )
