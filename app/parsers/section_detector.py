"""
Section detector to identify and segment resume content into standardized sections.
"""

import logging
import re
from typing import Any

logger = logging.getLogger(__name__)

# Predefined headers mapping to standard sections
_SECTION_HEADERS = {
    "summary": [
        r"^summary$",
        r"^professional\s+summary$",
        r"^profile$",
        r"^about\s+me$",
        r"^career\s+objective$",
        r"^objective$",
    ],
    "education": [
        r"^education$",
        r"^academic\s+background$",
        r"^academics$",
        r"^qualifications$",
        r"^educational\s+history$",
        r"^education\s+and\s+credentials$",
    ],
    "experience": [
        r"^experience$",
        r"^work\s+experience$",
        r"^professional\s+experience$",
        r"^employment\s+history$",
        r"^work\s+history$",
        r"^relevant\s+experience$",
    ],
    "projects": [
        r"^projects$",
        r"^key\s+projects$",
        r"^academic\s+projects$",
        r"^professional\s+projects$",
        r"^personal\s+projects$",
        r"^selected\s+projects$",
    ],
    "skills": [
        r"^skills$",
        r"^technical\s+skills$",
        r"^core\s+competencies$",
        r"^professional\s+skills$",
        r"^key\s+skills$",
        r"^areas\s+of\s+expertise$",
        r"^expertise$",
    ],
    "certifications": [
        r"^certifications$",
        r"^certifications\s+and\s+licenses$",
        r"^certificates$",
        r"^licenses$",
        r"^credentials$",
        r"^accreditations$",
    ],
    "achievements": [
        r"^achievements$",
        r"^accomplishments$",
        r"^awards$",
        r"^honors$",
        r"^awards\s+and\s+achievements$",
        r"^honors\s+and\s+awards$",
    ],
    "languages": [
        r"^languages$",
        r"^language\s+proficiency$",
        r"^spoken\s+languages$",
    ],
}


class SectionDetector:
    """Rule-based resume section segmenter."""

    def __init__(self) -> None:
        # Compile patterns for efficiency
        self._patterns = {
            section: [re.compile(p, re.IGNORECASE) for p in patterns]
            for section, patterns in _SECTION_HEADERS.items()
        }

    def detect_sections(self, clean_text: str) -> dict[str, Any]:
        """Detect and segment resume text into sections.

        Args:
            clean_text: Pre-cleaned raw resume text.

        Returns:
            A dictionary containing parsed sections (e.g. summary as str, others as list of str).
            If a section is missing, returns None for that section.
        """
        if not clean_text:
            return {sect: None for sect in _SECTION_HEADERS}

        lines = clean_text.split("\n")
        header_positions = []

        # ── Step 1: Detect lines that act as headers ─────────────────────────
        for idx, line in enumerate(lines):
            stripped_line = line.strip()
            # Headers are typically short. Skip long lines.
            if len(stripped_line) > 35 or len(stripped_line) < 2:
                continue

            for section, regexes in self._patterns.items():
                matched = False
                for r in regexes:
                    if r.match(stripped_line):
                        # Store the line index, line text length, and the section type
                        header_positions.append((idx, section))
                        matched = True
                        break
                if matched:
                    break

        # Sort positions by line index
        header_positions.sort(key=lambda x: x[0])

        # De-duplicate headers for the same section: only keep the first occurrence
        seen_sections = set()
        unique_headers = []
        for pos in header_positions:
            idx, section = pos
            if section not in seen_sections:
                unique_headers.append(pos)
                seen_sections.add(section)

        # ── Step 2: Segment text between headers ─────────────────────────────
        sections_data: dict[str, Any] = {sect: None for sect in _SECTION_HEADERS}

        for i, pos in enumerate(unique_headers):
            idx, section = pos
            start_line_idx = idx + 1
            
            # The section ends at the next header line or the end of the file
            if i + 1 < len(unique_headers):
                end_line_idx = unique_headers[i + 1][0]
            else:
                end_line_idx = len(lines)

            # Slice lines belonging to this section
            section_lines = lines[start_line_idx:end_line_idx]
            
            # Clean and filter empty lines/paragraphs
            cleaned_lines = [line.strip() for line in section_lines if line.strip()]

            if cleaned_lines:
                if section == "summary":
                    # For summary, return as a single joined block of text
                    sections_data[section] = "\n".join(cleaned_lines)
                else:
                    # For other sections, return as a list of strings
                    sections_data[section] = cleaned_lines
            else:
                # If section exists but has no content
                sections_data[section] = [] if section != "summary" else ""

        return sections_data
