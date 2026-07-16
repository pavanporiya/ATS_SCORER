"""
Unit tests for resume parser components: factory, cleaners, extractors, and services.
"""

import io
import unittest.mock as mock
import pytest
import docx

from app.core.exceptions import ParsingException, UnsupportedFileTypeException
from app.parsers.docx_parser import DocxParser
from app.parsers.parser_factory import ParserFactory
from app.parsers.parser_service import ParserService
from app.parsers.pdf_parser import PDFParser
from app.parsers.personal_info_extractor import PersonalInfoExtractor
from app.parsers.section_detector import SectionDetector
from app.parsers.skill_extractor import SkillExtractor
from app.parsers.text_cleaner import clean_text


# ── 1. Text Cleaner Tests ───────────────────────────────────────────────────

def test_clean_text_spaces_and_newlines() -> None:
    text = "  Hello   World. \t New   line. \n\n\n\n Multiple blank   lines.  "
    cleaned = clean_text(text)
    assert cleaned == "Hello World. New line.\n\nMultiple blank lines."


def test_clean_text_unicode_control() -> None:
    text = "Hello\x00World\x07!"
    cleaned = clean_text(text)
    assert cleaned == "HelloWorld!"


# ── 2. Parser Factory Tests ─────────────────────────────────────────────────

def test_parser_factory_success() -> None:
    assert isinstance(ParserFactory.get_parser(".pdf"), PDFParser)
    assert isinstance(ParserFactory.get_parser(".docx"), DocxParser)
    assert isinstance(ParserFactory.get_parser("PDF"), PDFParser)


def test_parser_factory_unsupported() -> None:
    with pytest.raises(UnsupportedFileTypeException):
        ParserFactory.get_parser(".txt")


# ── 3. Personal Info Extractor Tests ────────────────────────────────────────

def test_personal_info_extractor_success() -> None:
    resume_text = (
        "John Doe\n"
        "Software Engineer\n"
        "john.doe@example.com | (123) 456-7890\n"
        "linkedin.com/in/johndoe | github.com/johndoe\n"
        "https://johndoeportfolio.me\n"
    )
    extractor = PersonalInfoExtractor()
    info = extractor.extract_personal_info(resume_text)
    assert info["name"] == "John Doe"
    assert info["email"] == "john.doe@example.com"
    assert info["phone"] == "(123) 456-7890"
    assert info["linkedin"] == "linkedin.com/in/johndoe"
    assert info["github"] == "github.com/johndoe"
    assert info["portfolio"] == "https://johndoeportfolio.me"


def test_personal_info_extractor_missing() -> None:
    extractor = PersonalInfoExtractor()
    info = extractor.extract_personal_info("")
    assert info["name"] is None
    assert info["email"] is None
    assert info["phone"] is None


# ── 4. Skill Extractor Tests ────────────────────────────────────────────────

def test_skill_extractor_standard() -> None:
    # Match skills case-insensitively, check word boundary
    text = "Experienced in Python and SQL. Also using FastAPI. Ignore digital or gits."
    extractor = SkillExtractor()
    skills = extractor.extract_skills(text)
    assert "Python" in skills
    assert "SQL" in skills
    assert "FastAPI" in skills
    assert "Git" not in skills  # "gits" won't match exactly with \bGit\b unless we adjust pattern (but Git matches \bGit\b)


def test_skill_extractor_no_duplicates_and_sorting() -> None:
    text = "python, sql, Python, SQL, AWS, aws"
    extractor = SkillExtractor()
    skills = extractor.extract_skills(text)
    assert skills == ["AWS", "Python", "SQL"]


# ── 5. Section Detector Tests ───────────────────────────────────────────────

def test_section_detector_slicing() -> None:
    resume_text = (
        "John Doe\n"
        "SUMMARY\n"
        "This is my career summary.\n"
        "EDUCATION\n"
        "B.S. in Computer Science\n"
        "EXPERIENCE\n"
        "Software Developer at Tech Co."
    )
    detector = SectionDetector()
    sections = detector.detect_sections(resume_text)
    
    assert sections["summary"] == "This is my career summary."
    assert sections["education"] == ["B.S. in Computer Science"]
    assert sections["experience"] == ["Software Developer at Tech Co."]
    assert sections["projects"] is None


# ── 6. Fallback Parsing Logic in PDFParser ──────────────────────────────────

def test_pdf_parser_fallback_on_failure() -> None:
    parser = PDFParser()
    
    # Mock pdfplumber.open to raise an exception, forcing fallback to PyMuPDF
    with mock.patch("pdfplumber.open", side_effect=Exception("plumber error")):
        with mock.patch("fitz.open") as mock_fitz:
            mock_doc = mock.MagicMock()
            mock_doc.page_count = 1
            mock_page = mock.MagicMock()
            mock_page.get_text.return_value = "PyMuPDF extracted text"
            mock_doc.load_page.return_value = mock_page
            mock_fitz.return_value.__enter__.return_value = mock_doc

            text = parser.parse(b"dummy pdf bytes")
            assert text == "PyMuPDF extracted text"
            mock_fitz.assert_called_once()
