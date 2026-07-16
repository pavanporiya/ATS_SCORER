"""
Parser factory for creating resume parsers based on file type/extension.
"""

import logging

from app.core.exceptions import UnsupportedFileTypeException
from app.parsers.docx_parser import DocxParser
from app.parsers.parser_interface import ResumeParserInterface
from app.parsers.pdf_parser import PDFParser

logger = logging.getLogger(__name__)


class ParserFactory:
    """Factory to instantiate the appropriate parser for a given file type."""

    @staticmethod
    def get_parser(extension: str) -> ResumeParserInterface:
        """Instantiate and return a parser for the specified extension.

        Args:
            extension: File extension (e.g. '.pdf', '.docx').

        Returns:
            An instance of ResumeParserInterface.

        Raises:
            UnsupportedFileTypeException: If the file extension is not supported.
        """
        cleaned_ext = extension.strip().lower()
        if not cleaned_ext.startswith("."):
            cleaned_ext = f".{cleaned_ext}"

        if cleaned_ext == ".pdf":
            logger.info("ParserFactory selected: PDFParser")
            return PDFParser()
        elif cleaned_ext == ".docx":
            logger.info("ParserFactory selected: DocxParser")
            return DocxParser()
        else:
            logger.error("ParserFactory unsupported extension: %s", extension)
            raise UnsupportedFileTypeException(
                detail=f"Unsupported file extension '{extension}'. Only PDF and DOCX are allowed."
            )
