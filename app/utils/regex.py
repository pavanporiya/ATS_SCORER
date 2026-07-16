"""
Compiled regex patterns for resume parsing.

Pre-compiled patterns for extracting structured data
(email, phone, URLs, dates, etc.) from resume text.
"""

from __future__ import annotations

import re

# ── Contact Information ──────────────────────────────────────────────────────

EMAIL_PATTERN: re.Pattern[str] = re.compile(
    r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}",
)

PHONE_PATTERN: re.Pattern[str] = re.compile(
    r"(?:\+?\d{1,3}[-.\s]?)?\(?\d{2,4}\)?[-.\s]?\d{3,4}[-.\s]?\d{3,4}",
)

URL_PATTERN: re.Pattern[str] = re.compile(
    r"https?://[^\s<>\"']+|www\.[^\s<>\"']+",
)

LINKEDIN_PATTERN: re.Pattern[str] = re.compile(
    r"(?:https?://)?(?:www\.)?linkedin\.com/in/[\w-]+/?",
    re.IGNORECASE,
)

GITHUB_PATTERN: re.Pattern[str] = re.compile(
    r"(?:https?://)?(?:www\.)?github\.com/[\w-]+/?",
    re.IGNORECASE,
)

# ── Dates ────────────────────────────────────────────────────────────────────

DATE_RANGE_PATTERN: re.Pattern[str] = re.compile(
    r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s*"
    r"\d{4}\s*[-–—]\s*"
    r"(?:(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s*\d{4}|Present|Current)",
    re.IGNORECASE,
)

# ── Section Headers ──────────────────────────────────────────────────────────

SECTION_HEADER_PATTERN: re.Pattern[str] = re.compile(
    r"^(?:EDUCATION|EXPERIENCE|WORK\s+EXPERIENCE|SKILLS|SUMMARY|OBJECTIVE|"
    r"CERTIFICATIONS?|PROJECTS?|AWARDS?|PUBLICATIONS?|LANGUAGES?|"
    r"PROFESSIONAL\s+EXPERIENCE|TECHNICAL\s+SKILLS|REFERENCES?|"
    r"VOLUNTEER|ACTIVITIES|INTERESTS)\s*$",
    re.IGNORECASE | re.MULTILINE,
)
