"""
Analysis service — orchestrates the full ATS analysis pipeline.

Coordinates parsing, ATS scoring, and AI suggestion generation.
Contains no analysis logic — delegates to domain modules.
"""

from __future__ import annotations

import logging
from typing import Any

from app.ats_engine.scorer import ATSScorer
from app.services.resume_service import ResumeService

logger = logging.getLogger(__name__)


class AnalysisService:
    """Orchestrate the end-to-end resume analysis pipeline.

    Pipeline: Parse → Score → (Optional) JD Match → AI Suggestions

    Usage:
        service = AnalysisService()
        result = service.analyze(file_bytes=data, filename="resume.pdf")
        result = service.analyze_with_jd(
            file_bytes=data, filename="resume.pdf", job_description=jd,
        )
    """

    def __init__(
        self,
        resume_service: ResumeService | None = None,
        ats_scorer: ATSScorer | None = None,
    ) -> None:
        self._resume_service = resume_service or ResumeService()
        self._ats_scorer = ats_scorer or ATSScorer()

    def analyze(
        self,
        file_bytes: bytes,
        filename: str,
    ) -> dict[str, Any]:
        """Run the full analysis pipeline on an uploaded resume.

        Args:
            file_bytes: Raw bytes of the uploaded file.
            filename: Original filename.

        Returns:
            Complete analysis results including scores and suggestions.

        Raises:
            ParsingException: If resume parsing fails.
            ATSEngineException: If ATS scoring fails.
        """
        logger.info("Starting analysis — filename=%s", filename)
        raise NotImplementedError(
            "AnalysisService.analyze() is not yet implemented."
        )

    def analyze_with_jd(
        self,
        file_bytes: bytes,
        filename: str,
        job_description: str,
    ) -> dict[str, Any]:
        """Run the full analysis pipeline with job description comparison.

        Args:
            file_bytes: Raw bytes of the uploaded file.
            filename: Original filename.
            job_description: Raw text of the job description.

        Returns:
            Complete analysis results including JD match details.

        Raises:
            ParsingException: If resume parsing fails.
            ATSEngineException: If ATS scoring fails.
        """
        logger.info("Starting analysis with JD — filename=%s", filename)
        raise NotImplementedError(
            "AnalysisService.analyze_with_jd() is not yet implemented."
        )
