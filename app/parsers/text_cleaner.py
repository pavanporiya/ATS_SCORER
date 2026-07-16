"""
Text cleaner module to clean and normalize raw text content.
"""

import re
import unicodedata

# Regex to match control characters and unicode formatting markers
_CONTROL_CHAR_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f-\x9f]")


def clean_text(text: str) -> str:
    """Clean raw extracted text from resumes.

    Removes/collapses:
      - Extra spaces
      - Duplicate blank lines
      - Tabs (replaced with spaces)
      - Unicode control characters and formatting markers

    Args:
        text: Raw text to clean.

    Returns:
        The cleaned, normalized text string.
    """
    if not text:
        return ""

    # Normalize unicode encoding (NFC standard representation)
    text = unicodedata.normalize("NFC", text)

    # Remove non-printable control characters
    text = _CONTROL_CHAR_RE.sub("", text)

    # Replace tabs and other non-standard whitespace characters with regular space
    text = text.replace("\t", " ")

    # Normalize newlines (convert Windows \r\n and old Mac \r to \n)
    text = text.replace("\r\n", "\n").replace("\r", "\n")

    # Replace duplicate blank lines (3 or more newlines replaced with 2 newlines)
    text = re.sub(r"\n{3,}", "\n\n", text)

    # Collapse extra horizontal spaces (2 or more spaces replaced with 1 space)
    text = re.sub(r"[ \t\u00A0\u1680\u180E\u2000-\u200B\u202F\u205F\u3000]{2,}", " ", text)

    # Clean up spaces around newlines
    lines = [line.strip() for line in text.split("\n")]

    # Join lines back
    cleaned_text = "\n".join(lines).strip()

    return cleaned_text
