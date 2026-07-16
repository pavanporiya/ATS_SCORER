"""
Shared FastAPI dependencies and upload validators.
"""

from __future__ import annotations

import logging
from pathlib import PurePath

from fastapi import UploadFile

from app.core.config import Settings, get_settings
from app.core.exceptions import BadRequestException, FileTooLargeException, UnsupportedFileTypeException
from app.services.resume_service import ResumeService
from app.utils.constants import ALLOWED_FILE_EXTENSIONS, MIME_TYPES
from app.utils.helpers import bytes_to_mb

logger = logging.getLogger(__name__)


def get_app_settings() -> Settings:
    """Provide the application Settings as a dependency."""
    return get_settings()


def get_resume_service() -> ResumeService:
    """Provide the ResumeService instance as a dependency.

    Avoids FastAPI constructor dependency resolution issues with union types.
    """
    return ResumeService()


async def validate_upload_file(file: UploadFile | None = None) -> tuple[bytes, str]:
    """Validate an uploaded file's type, MIME type, and size, then return its bytes and name.

    Args:
        file: The uploaded file from the request form.

    Returns:
        A tuple of (file_bytes, filename).

    Raises:
        BadRequestException: If the file is missing or empty.
        UnsupportedFileTypeException: If the file extension or MIME type is not allowed.
        FileTooLargeException: If the file exceeds the size limit.
    """
    logger.info("Upload validation started")

    # 1. Validate file exists
    if not file or not file.filename:
        logger.error("Validation error: No file uploaded or filename missing")
        raise BadRequestException(detail="No file uploaded or file is invalid.")

    filename = file.filename
    ext = PurePath(filename).suffix.lower()

    # 2. Validate extension
    if ext not in ALLOWED_FILE_EXTENSIONS:
        logger.error("Validation error: Unsupported extension %s for file %s", ext, filename)
        raise UnsupportedFileTypeException(
            detail=f"File extension '{ext}' is not supported. Allowed extensions: {sorted(list(ALLOWED_FILE_EXTENSIONS))}"
        )

    # 3. Validate MIME type
    content_type = file.content_type
    expected_mime = MIME_TYPES.get(ext)
    
    is_valid_mime = False
    if ext == ".pdf" and content_type == "application/pdf":
        is_valid_mime = True
    elif ext == ".docx":
        valid_docx_mimes = [
            "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            "application/msword",
            "application/octet-stream",
        ]
        if content_type in valid_docx_mimes:
            is_valid_mime = True

    if not is_valid_mime:
        logger.error("Validation error: Mismatch MIME type %s for extension %s", content_type, ext)
        raise UnsupportedFileTypeException(
            detail=f"File content type '{content_type}' does not match expected format for extension '{ext}'."
        )

    # 4. Read and validate size & empty file
    file_bytes = await file.read()
    size_bytes = len(file_bytes)

    if size_bytes == 0:
        logger.error("Validation error: Uploaded file is empty (0 bytes)")
        raise BadRequestException(detail="Uploaded file is empty (0 bytes).")

    settings = get_settings()
    size_mb = bytes_to_mb(size_bytes)
    if size_mb > settings.UPLOAD_MAX_SIZE_MB:
        logger.error("Validation error: File size %s MB exceeds limit %s MB", size_mb, settings.UPLOAD_MAX_SIZE_MB)
        raise FileTooLargeException(
            detail=f"File size ({size_mb:.2f} MB) exceeds the maximum limit of {settings.UPLOAD_MAX_SIZE_MB} MB."
        )

    logger.info("Upload validation completed successfully: %s (size: %.2f MB)", filename, size_mb)
    return file_bytes, filename
