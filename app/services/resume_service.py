"""
Resume service — orchestrates resume parsing.

Coordinates between the API layer and the parsers module.
Contains no parsing logic — delegates to ParserService.
"""

from __future__ import annotations

import logging
from typing import Any

from app.parsers.parser_service import ParserService

logger = logging.getLogger(__name__)


class ResumeService:
    """Orchestrate resume upload and parsing.

    Usage:
        service = ResumeService()
        parsed = service.parse_resume(file_bytes=data, filename="resume.pdf")
    """

    def __init__(
        self,
        parser_service: ParserService | None = None,
    ) -> None:
        self._parser_service = parser_service or ParserService()

    def parse_resume(
        self,
        file_bytes: bytes,
        filename: str,
    ) -> dict[str, Any]:
        """Parse an uploaded resume file.

        Args:
            file_bytes: Raw bytes of the uploaded file.
            filename: Original filename.

        Returns:
            Parsed resume content dictionary.

        Raises:
            UnsupportedFileTypeException: If the file type is not supported.
            ParsingException: If parsing fails.
        """
        logger.info("ResumeService: Orchestrating parse for filename=%s", filename)
        return self._parser_service.parse_resume(file_bytes=file_bytes, filename=filename)
