"""
Parser service orchestrating the parsing, cleaning, and extraction pipeline.
"""

import logging
from pathlib import PurePath
from typing import Any

from app.parsers.parser_factory import ParserFactory
from app.parsers.personal_info_extractor import PersonalInfoExtractor
from app.parsers.section_detector import SectionDetector
from app.parsers.skill_extractor import SkillExtractor
from app.parsers.text_cleaner import clean_text

logger = logging.getLogger(__name__)


class ParserService:
    """Orchestrates the entire resume text extraction and structure analysis pipeline."""

    def __init__(
        self,
        parser_factory: ParserFactory | None = None,
        section_detector: SectionDetector | None = None,
        personal_info_extractor: PersonalInfoExtractor | None = None,
        skill_extractor: SkillExtractor | None = None,
    ) -> None:
        self._parser_factory = parser_factory or ParserFactory()
        self._section_detector = section_detector or SectionDetector()
        self._personal_info_extractor = personal_info_extractor or PersonalInfoExtractor()
        self._skill_extractor = skill_extractor or SkillExtractor()

    def parse_resume(self, file_bytes: bytes, filename: str) -> dict[str, Any]:
        """Orchestrate the parsing pipeline on raw file bytes.

        Args:
            file_bytes: Raw bytes of the uploaded resume document.
            filename: Name of the file (used to extract extension).

        Returns:
            A structured dict matching the ResumeParseResponse schema.

        Raises:
            UnsupportedFileTypeException: If the file extension is not supported.
            ParsingException: If parsing fails or the file is corrupted.
        """
        logger.info("Starting parsing pipeline for file: %s", filename)
        
        # 1. Select and invoke parser
        ext = PurePath(filename).suffix.lower()
        parser = self._parser_factory.get_parser(ext)
        raw_extracted_text = parser.parse(file_bytes)
        logger.info("Parsing successful. Text length: %d characters", len(raw_extracted_text))

        # 2. Clean the text
        cleaned = clean_text(raw_extracted_text)
        logger.info("Text cleaning completed")

        # 3. Detect sections
        sections = self._section_detector.detect_sections(cleaned)
        logger.info("Section detection completed")

        # 4. Extract personal info
        personal_info = self._personal_info_extractor.extract_personal_info(cleaned)
        logger.info("Personal info extraction completed")

        # 5. Extract skills
        skills = self._skill_extractor.extract_skills(cleaned)
        logger.info("Skill extraction completed. Matched %d skills", len(skills))

        # 6. Construct structured response output
        # If a section was not found by SectionDetector (i.e. is None), we return None.
        # But wait! If the skills section exists, do we merge or keep it distinct?
        # The prompt says: "Return exactly: ... 'skills': [], ...".
        # Wait, the "skills" field in the root of the JSON should contain the extracted skills list.
        # Let's ensure the response structure has the extracted skills list directly in the "skills" field.
        structured_data = {
            "personal_info": personal_info,
            "summary": sections.get("summary"),
            "education": sections.get("education"),
            "experience": sections.get("experience"),
            "projects": sections.get("projects"),
            "skills": skills,  # Put matched skills here
            "certifications": sections.get("certifications"),
            "achievements": sections.get("achievements"),
            "languages": sections.get("languages"),
            "raw_text": cleaned,
        }

        logger.info("Pipeline orchestration complete for file: %s", filename)
        return structured_data
