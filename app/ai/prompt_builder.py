"""
Prompt builder — constructs prompts for different AI analysis tasks.

Centralizes prompt engineering so that prompts are consistent,
versioned, and easy to iterate on.
"""

from __future__ import annotations

import logging
from typing import Any

logger = logging.getLogger(__name__)


class PromptBuilder:
    """Build structured prompts for LLM-based analysis tasks.

    Usage:
        builder = PromptBuilder()
        prompt = builder.build_improvement_prompt(parsed_resume=data, scores=scores)
        prompt = builder.build_career_advice_prompt(parsed_resume=data)
    """

    def build_improvement_prompt(
        self,
        parsed_resume: dict[str, Any],
        scores: dict[str, Any],
    ) -> str:
        """Build a prompt for resume improvement suggestions.

        Args:
            parsed_resume: Parsed resume content.
            scores: ATS scoring results.

        Returns:
            Formatted prompt string for the LLM.
        """
        raise NotImplementedError(
            "PromptBuilder.build_improvement_prompt() is not yet implemented."
        )

    def build_career_advice_prompt(
        self,
        parsed_resume: dict[str, Any],
    ) -> str:
        """Build a prompt for career advice generation.

        Args:
            parsed_resume: Parsed resume content.

        Returns:
            Formatted prompt string for the LLM.
        """
        raise NotImplementedError(
            "PromptBuilder.build_career_advice_prompt() is not yet implemented."
        )

    def build_jd_comparison_prompt(
        self,
        parsed_resume: dict[str, Any],
        job_description: str,
    ) -> str:
        """Build a prompt for resume-to-JD comparison analysis.

        Args:
            parsed_resume: Parsed resume content.
            job_description: Raw job description text.

        Returns:
            Formatted prompt string for the LLM.
        """
        raise NotImplementedError(
            "PromptBuilder.build_jd_comparison_prompt() is not yet implemented."
        )
