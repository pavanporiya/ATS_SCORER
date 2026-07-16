"""
Input validators — file validation and input sanitization.

Provides reusable validation functions for uploaded files
and user inputs.
"""

from __future__ import annotations

import logging

from app.core.config import get_settings
from app.core.exceptions import FileTooLargeException, UnsupportedFileTypeException
from app.utils.constants import ALLOWED_FILE_EXTENSIONS
from app.utils.helpers import bytes_to_mb, get_file_extension

logger = logging.getLogger(__name__)


def validate_file_extension(filename: str) -> str:
    """Validate that a file has an allowed extension.

    Args:
        filename: Original filename.

    Returns:
        The normalized file extension.

    Raises:
        UnsupportedFileTypeException: If the extension is not allowed.
    """
    ext = get_file_extension(filename)
    if ext not in ALLOWED_FILE_EXTENSIONS:
        raise UnsupportedFileTypeException(
            detail=f"File extension '{ext}' is not supported. "
            f"Allowed: {sorted(ALLOWED_FILE_EXTENSIONS)}",
        )
    return ext


def validate_file_size(file_bytes: bytes) -> int:
    """Validate that a file does not exceed the size limit.

    Args:
        file_bytes: Raw bytes of the uploaded file.

    Returns:
        The file size in bytes.

    Raises:
        FileTooLargeException: If the file exceeds the configured limit.
    """
    settings = get_settings()
    size_bytes = len(file_bytes)
    size_mb = bytes_to_mb(size_bytes)
    max_mb = settings.UPLOAD_MAX_SIZE_MB

    if size_mb > max_mb:
        raise FileTooLargeException(
            detail=f"File size ({size_mb} MB) exceeds the limit ({max_mb} MB).",
        )

    return size_bytes
