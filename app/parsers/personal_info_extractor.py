"""
Personal information extractor to parse Name, Email, Phone, and social links using Regex.
"""

import logging
import re
from typing import Any

logger = logging.getLogger(__name__)

# Compile regex patterns for efficiency
EMAIL_RE = re.compile(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}")
PHONE_RE = re.compile(
    r"(?:\+?\d{1,3}[-.\s]?)?\(?\d{2,4}\)?[-.\s]?\d{3,4}[-.\s]?\d{3,4}"
)
LINKEDIN_RE = re.compile(
    r"(?:https?://)?(?:www\.)?linkedin\.com/in/[\w\-]+/?", re.IGNORECASE
)
GITHUB_RE = re.compile(
    r"(?:https?://)?(?:www\.)?github\.com/[\w\-]+/?", re.IGNORECASE
)
ANY_URL_RE = re.compile(r"https?://[^\s<>\"']+|www\.[^\s<>\"']+")

# Regex to check if a string consists of 2 to 4 capitalized name parts (letters, periods, hyphens, single quotes)
NAME_RE = re.compile(
    r"^[A-Z][a-zA-Z'\-.]*(?:\s+[A-Z][a-zA-Z'\-.]*){1,3}$"
)


class PersonalInfoExtractor:
    """Extracts contact details and candidate name from resume text using regular expressions."""

    def extract_personal_info(self, raw_text: str) -> dict[str, str | None]:
        """Extract personal details from the raw resume text.

        Args:
            raw_text: The complete raw or cleaned resume text.

        Returns:
            A dictionary containing name, email, phone, linkedin, github, and portfolio.
            If any detail is not found, returns None for that field.
        """
        result: dict[str, str | None] = {
            "name": None,
            "email": None,
            "phone": None,
            "linkedin": None,
            "github": None,
            "portfolio": None,
        }

        if not raw_text:
            return result

        # ── 1. Extract Email ──────────────────────────────────────────────────
        email_match = EMAIL_RE.search(raw_text)
        if email_match:
            result["email"] = email_match.group(0).strip()

        # ── 2. Extract Phone Number ───────────────────────────────────────────
        phone_match = PHONE_RE.search(raw_text)
        if phone_match:
            result["phone"] = phone_match.group(0).strip()

        # ── 3. Extract LinkedIn URL ───────────────────────────────────────────
        linkedin_match = LINKEDIN_RE.search(raw_text)
        if linkedin_match:
            result["linkedin"] = linkedin_match.group(0).strip().rstrip("/")

        # ── 4. Extract GitHub URL ─────────────────────────────────────────────
        github_match = GITHUB_RE.search(raw_text)
        if github_match:
            result["github"] = github_match.group(0).strip().rstrip("/")

        # ── 5. Extract Portfolio Website ──────────────────────────────────────
        # Find all URLs and pick the first one that is not LinkedIn or GitHub
        urls = ANY_URL_RE.findall(raw_text)
        for url in urls:
            cleaned_url = url.strip().rstrip("/")
            if "linkedin.com" not in cleaned_url.lower() and "github.com" not in cleaned_url.lower():
                result["portfolio"] = cleaned_url
                break

        # ── 6. Extract Full Name ──────────────────────────────────────────────
        # Look at the first 5 lines of the resume text
        lines = [line.strip() for line in raw_text.split("\n") if line.strip()]
        candidate_lines = lines[:5]

        # Scan candidate lines for a capitalized word sequence matching NAME_RE
        name_found = False
        for line in candidate_lines:
            # Skip if the line contains a known contact detail or resume keyword
            if (
                EMAIL_RE.search(line)
                or PHONE_RE.search(line)
                or ANY_URL_RE.search(line)
                or any(keyword in line.lower() for keyword in ["resume", "cv", "curriculum vitae", "page", "contact"])
            ):
                continue

            if NAME_RE.match(line):
                result["name"] = line
                name_found = True
                break

        # Fallback: if no line matched NAME_RE, pick the first non-empty line
        # that doesn't contain an email, phone, url, or common resume header keywords
        if not name_found:
            for line in candidate_lines:
                if (
                    EMAIL_RE.search(line)
                    or PHONE_RE.search(line)
                    or ANY_URL_RE.search(line)
                    or any(keyword in line.lower() for keyword in ["resume", "cv", "curriculum vitae", "page", "contact"])
                ):
                    continue
                # Pick this line if it's 2-4 words long
                words = line.split()
                if 2 <= len(words) <= 4:
                    result["name"] = line
                    break

        return result
