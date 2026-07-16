"""
Custom exception hierarchy and FastAPI exception handlers.

Usage:
    from app.core.exceptions import ParsingException
    raise ParsingException(detail="Could not extract text from PDF")

Handlers are registered with the FastAPI app in main.py.
"""

import logging

from fastapi import Request
from fastapi.responses import JSONResponse

logger = logging.getLogger(__name__)


# ── Base Exception ───────────────────────────────────────────────────────────


class AppException(Exception):
    """Base exception for all application-level errors."""

    def __init__(
        self,
        status_code: int = 500,
        detail: str = "An unexpected error occurred.",
        error_code: str = "INTERNAL_ERROR",
    ) -> None:
        self.status_code = status_code
        self.detail = detail
        self.error_code = error_code
        super().__init__(self.detail)


# ── HTTP Exceptions ─────────────────────────────────────────────────────────


class NotFoundException(AppException):
    """Raised when a requested resource is not found."""

    def __init__(self, detail: str = "Resource not found.") -> None:
        super().__init__(status_code=404, detail=detail, error_code="NOT_FOUND")


class BadRequestException(AppException):
    """Raised when the request is malformed or invalid."""

    def __init__(self, detail: str = "Bad request.") -> None:
        super().__init__(status_code=400, detail=detail, error_code="BAD_REQUEST")


class ConflictException(AppException):
    """Raised on resource conflicts (e.g. duplicates)."""

    def __init__(self, detail: str = "Conflict.") -> None:
        super().__init__(status_code=409, detail=detail, error_code="CONFLICT")


class InternalServerException(AppException):
    """Raised for unexpected internal errors."""

    def __init__(self, detail: str = "Internal server error.") -> None:
        super().__init__(
            status_code=500, detail=detail, error_code="INTERNAL_ERROR"
        )


# ── Domain Exceptions ───────────────────────────────────────────────────────


class ParsingException(AppException):
    """Raised when resume parsing fails."""

    def __init__(self, detail: str = "Failed to parse the uploaded file.") -> None:
        super().__init__(
            status_code=422, detail=detail, error_code="PARSING_ERROR"
        )


class UnsupportedFileTypeException(AppException):
    """Raised when an uploaded file type is not supported."""

    def __init__(self, detail: str = "Unsupported file type.") -> None:
        super().__init__(
            status_code=415, detail=detail, error_code="UNSUPPORTED_FILE_TYPE"
        )


class FileTooLargeException(AppException):
    """Raised when an uploaded file exceeds the size limit."""

    def __init__(self, detail: str = "File size exceeds the allowed limit.") -> None:
        super().__init__(
            status_code=413, detail=detail, error_code="FILE_TOO_LARGE"
        )


class ATSEngineException(AppException):
    """Raised when the ATS scoring engine encounters an error."""

    def __init__(self, detail: str = "ATS engine error.") -> None:
        super().__init__(
            status_code=500, detail=detail, error_code="ATS_ENGINE_ERROR"
        )


class AIServiceException(AppException):
    """Raised when the AI/LLM service encounters an error."""

    def __init__(self, detail: str = "AI service error.") -> None:
        super().__init__(
            status_code=502, detail=detail, error_code="AI_SERVICE_ERROR"
        )


class ReportGenerationException(AppException):
    """Raised when report generation fails."""

    def __init__(self, detail: str = "Failed to generate report.") -> None:
        super().__init__(
            status_code=500, detail=detail, error_code="REPORT_GENERATION_ERROR"
        )


# ── FastAPI Exception Handlers ──────────────────────────────────────────────


async def app_exception_handler(request: Request, exc: AppException) -> JSONResponse:
    """Handle known application exceptions and return a structured JSON error."""
    logger.warning(
        "AppException — code=%s, error=%s, detail=%s, path=%s",
        exc.status_code,
        exc.error_code,
        exc.detail,
        request.url.path,
    )
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": exc.error_code,
            "detail": exc.detail,
        },
    )


async def unhandled_exception_handler(
    request: Request, exc: Exception
) -> JSONResponse:
    """Catch-all handler for unexpected exceptions."""
    logger.exception(
        "Unhandled exception — path=%s, error=%s",
        request.url.path,
        str(exc),
    )
    return JSONResponse(
        status_code=500,
        content={
            "error": "INTERNAL_ERROR",
            "detail": "An unexpected error occurred. Please try again later.",
        },
    )
