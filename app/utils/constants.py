"""
Application-wide constants.

Centralized location for magic values, enumerations,
and configuration constants used across modules.
"""

from __future__ import annotations

# ── File Types ───────────────────────────────────────────────────────────────

ALLOWED_FILE_EXTENSIONS: frozenset[str] = frozenset({".pdf", ".docx"})

MIME_TYPES: dict[str, str] = {
    ".pdf": "application/pdf",
    ".docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
}

# ── Resume Sections ─────────────────────────────────────────────────────────

STANDARD_SECTIONS: list[str] = [
    "Contact Information",
    "Summary",
    "Objective",
    "Work Experience",
    "Education",
    "Skills",
    "Certifications",
    "Projects",
    "Awards",
    "Publications",
    "Languages",
    "Volunteer Experience",
    "References",
]

REQUIRED_SECTIONS: list[str] = [
    "Contact Information",
    "Work Experience",
    "Education",
    "Skills",
]

# ── Scoring ──────────────────────────────────────────────────────────────────

MAX_SCORE: int = 100
MIN_SCORE: int = 0

SCORE_THRESHOLDS: dict[str, int] = {
    "excellent": 85,
    "good": 70,
    "fair": 50,
    "poor": 0,
}
