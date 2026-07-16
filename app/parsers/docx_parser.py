"""
DOCX resume parser using python-docx.
"""

import io
import logging

import docx

from app.core.exceptions import ParsingException
from app.parsers.parser_interface import ResumeParserInterface

logger = logging.getLogger(__name__)


class DocxParser(ResumeParserInterface):
    """Parses DOCX documents and extracts text."""

    def parse(self, file_bytes: bytes) -> str:
        """Parse raw DOCX bytes and extract raw text content.

        Args:
            file_bytes: The raw DOCX file bytes.

        Returns:
            The extracted text content.

        Raises:
            ParsingException: If parsing fails or the file is corrupted.
        """
        if not file_bytes:
            raise ParsingException("Cannot parse empty file bytes.")

        try:
            logger.info("Attempting to parse DOCX using python-docx")
            doc = docx.Document(io.BytesIO(file_bytes))
            text_content = []

            # Extract from paragraphs
            for paragraph in doc.paragraphs:
                if paragraph.text:
                    text_content.append(paragraph.text)

            # Extract from tables
            for table in doc.tables:
                for row in table.rows:
                    row_text = []
                    for cell in row.cells:
                        if cell.text:
                            # Avoid adding exact duplicate cell text if it spans multiple cells
                            cell_cleaned = cell.text.strip()
                            if cell_cleaned and (not row_text or row_text[-1] != cell_cleaned):
                                row_text.append(cell_cleaned)
                    if row_text:
                        text_content.append(" | ".join(row_text))

            full_text = "\n".join(text_content).strip()
            if not full_text:
                raise ParsingException("DOCX file contains no readable text content.")

            logger.info("Successfully parsed DOCX using python-docx")
            return full_text

        except Exception as e:
            logger.error("DOCX parsing failed: %s", str(e), exc_info=True)
            raise ParsingException(f"Failed to parse DOCX document: {str(e)}") from e
