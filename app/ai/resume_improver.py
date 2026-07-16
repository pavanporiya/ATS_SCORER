"""
Resume improver — generates AI-powered improvement suggestions.

Uses the LLM client to provide actionable suggestions
for improving resume content, structure, and ATS compatibility.
"""

from __future__ import annotations

import logging
from typing import Any

from app.ai.llm import LLMClient

logger = logging.getLogger(__name__)


class ResumeImprover:
    """Generate AI-powered resume improvement suggestions.

    Uses dependency injection to receive the LLM client,
    making it testable and provider-agnostic.

    Usage:
        improver = ResumeImprover(llm_client=client)
        suggestions = improver.suggest_improvements(
            parsed_resume=data,
            scores=scores,
        )
    """

    def __init__(self, llm_client: LLMClient) -> None:
        self._llm_client = llm_client

    def suggest_improvements(
        self,
        parsed_resume: dict[str, Any],
        scores: dict[str, Any],
    ) -> dict[str, Any]:
        """Generate improvement suggestions for a resume.

        Args:
            parsed_resume: Parsed resume content.
            scores: ATS scoring results.

        Returns:
            Dictionary with categorized improvement suggestions.

        Raises:
            app.core.exceptions.AIServiceException: If the AI service fails.
        """
        raise NotImplementedError(
            "ResumeImprover.suggest_improvements() is not yet implemented."
        )
