"""
Common schemas — shared base models and enumerations.

Provides reusable base response models and error schemas
used across all API endpoints.
"""

from __future__ import annotations

from enum import StrEnum

from pydantic import BaseModel, ConfigDict


class StatusEnum(StrEnum):
    """Standard response status values."""

    SUCCESS = "success"
    ERROR = "error"
    PENDING = "pending"


class ErrorDetail(BaseModel):
    """Structured error detail for API error responses."""

    model_config = ConfigDict(frozen=True)

    error: str
    detail: str


class BaseResponse(BaseModel):
    """Base response model with standard metadata fields.

    All API response schemas should inherit from this.
    """

    model_config = ConfigDict(from_attributes=True)

    status: StatusEnum = StatusEnum.SUCCESS
    message: str = ""
