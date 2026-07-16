"""
General helper functions.

Utility functions used across multiple modules that don't
belong to a specific domain.
"""

from __future__ import annotations

from pathlib import PurePath


def get_file_extension(filename: str) -> str:
    """Extract and normalize the file extension from a filename.

    Args:
        filename: Original filename (e.g., "resume.PDF").

    Returns:
        Lowercase file extension including the dot (e.g., ".pdf").
    """
    return PurePath(filename).suffix.lower()


def truncate_text(text: str, max_length: int = 500, suffix: str = "...") -> str:
    """Truncate text to a maximum length with a suffix.

    Args:
        text: Input text to truncate.
        max_length: Maximum allowed length (default: 500).
        suffix: String to append when truncated (default: "...").

    Returns:
        Truncated text with suffix, or original text if short enough.
    """
    if len(text) <= max_length:
        return text
    return text[: max_length - len(suffix)] + suffix


def bytes_to_mb(size_bytes: int) -> float:
    """Convert bytes to megabytes.

    Args:
        size_bytes: Size in bytes.

    Returns:
        Size in megabytes, rounded to 2 decimal places.
    """
    return round(size_bytes / (1024 * 1024), 2)
