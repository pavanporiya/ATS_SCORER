"""
PDF resume parser implementing pdfplumber with PyMuPDF (fitz) fallback.
"""

import io
import logging

import fitz  # PyMuPDF
import pdfplumber

from app.core.exceptions import ParsingException
from app.parsers.parser_interface import ResumeParserInterface

logger = logging.getLogger(__name__)


class PDFParser(ResumeParserInterface):
    """Parses PDF documents and extracts text, falling back to PyMuPDF on error."""

    def parse(self, file_bytes: bytes) -> str:
        """Parse raw PDF bytes and extract raw text content.

        Args:
            file_bytes: The raw PDF file bytes.

        Returns:
            The extracted text content.

        Raises:
            ParsingException: If parsing fails or the file is corrupted.
        """
        if not file_bytes:
            raise ParsingException("Cannot parse empty file bytes.")

        text_content = []

        # ── Primary attempt: pdfplumber ─────────────────────────────────────
        try:
            logger.info("Attempting to parse PDF using pdfplumber")
            with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
                # Basic validation to see if pdfplumber can open and read pages
                if not pdf.pages:
                    raise ParsingException("PDF has no pages according to pdfplumber.")
                for page_num, page in enumerate(pdf.pages, start=1):
                    page_text = page.extract_text()
                    if page_text:
                        text_content.append(page_text)
            
            full_text = "\n".join(text_content).strip()
            if full_text:
                logger.info("Successfully parsed PDF using pdfplumber")
                return full_text
            else:
                logger.warning("pdfplumber returned empty text, falling back to PyMuPDF")

        except Exception as e:
            logger.warning(
                "Primary PDF parser (pdfplumber) failed: %s. Falling back to PyMuPDF.",
                str(e),
                exc_info=True,
            )

        # ── Secondary attempt (Fallback): PyMuPDF (fitz) ──────────────────
        try:
            logger.info("Attempting to parse PDF using PyMuPDF (fitz)")
            text_content = []
            with fitz.open(stream=file_bytes, filetype="pdf") as doc:
                if doc.page_count == 0:
                    raise ParsingException("PDF has no pages according to PyMuPDF.")
                for page_num in range(doc.page_count):
                    page = doc.load_page(page_num)
                    page_text = page.get_text()
                    if page_text:
                        text_content.append(page_text)

            full_text = "\n".join(text_content).strip()
            if full_text:
                logger.info("Successfully parsed PDF using PyMuPDF (fitz)")
                return full_text
            else:
                raise ParsingException("Both pdfplumber and PyMuPDF returned empty text.")

        except Exception as e:
            logger.error("Fallback PDF parser (PyMuPDF) failed: %s", str(e), exc_info=True)
            raise ParsingException(f"Failed to parse PDF document: {str(e)}") from e
