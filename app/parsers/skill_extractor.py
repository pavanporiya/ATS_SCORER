"""
Skill extractor matching resume text against a predefined list of skills.
"""

import logging
import re

logger = logging.getLogger(__name__)

# Default predefined skills list
DEFAULT_SKILLS = [
    "Python",
    "SQL",
    "Excel",
    "Power BI",
    "Tableau",
    "FastAPI",
    "Flask",
    "Docker",
    "Git",
    "GitHub",
    "AWS",
    "Azure",
    "Pandas",
    "NumPy",
    "Matplotlib",
    "Seaborn",
    "JavaScript",
    "React",
    "MongoDB",
    "PostgreSQL",
    "SQLite",
]


class SkillExtractor:
    """Extracts predefined skills case-insensitively from resume text."""

    def __init__(self, skill_list: list[str] | None = None) -> None:
        self.skills = skill_list if skill_list is not None else DEFAULT_SKILLS
        # Build dictionary of compiled regexes with word boundaries for each skill.
        # Escaping is useful for skills like 'C++' or '.NET' if we add them, but good practice anyway.
        # We use re.IGNORECASE to match case-insensitively.
        self._compiled_regexes = {}
        for skill in self.skills:
            escaped_skill = re.escape(skill)
            # Use word boundaries around the skill name to ensure full matches.
            # Handle special cases: e.g. skill ending with non-alphanumeric doesn't need \b at end (like C++)
            pattern = rf"\b{escaped_skill}\b"
            self._compiled_regexes[skill] = re.compile(pattern, re.IGNORECASE)

    def extract_skills(self, text: str) -> list[str]:
        """Search text and return matched skills in a sorted list.

        Args:
            text: Resume text to extract skills from.

        Returns:
            A sorted list of matched skill names (matching original casing in the skill list).
        """
        if not text:
            return []

        matched_skills = set()
        for skill, regex in self._compiled_regexes.items():
            if regex.search(text):
                matched_skills.add(skill)

        return sorted(list(matched_skills))
