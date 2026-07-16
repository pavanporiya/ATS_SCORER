"""
Report schemas — request/response models for report generation.

Pydantic v2 models for report requests and responses.
"""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class ReportRequest(BaseModel):
    """Request model for PDF report generation."""

    model_config = ConfigDict(from_attributes=True)

    overall_score: float = Field(..., ge=0, le=100, description="Overall ATS score")
    breakdown: list[dict] = Field(
        default_factory=list,
        description="Per-category score breakdown data",
    )
    suggestions: list[dict] = Field(
        default_factory=list,
        description="Improvement suggestions data",
    )
    summary: str = Field(default="", description="Analysis summary text")
    filename: str = Field(default="resume", description="Original resume filename")


class ReportResponse(BaseModel):
    """Response metadata for a generated report."""

    model_config = ConfigDict(from_attributes=True)

    filename: str = Field(..., description="Generated report filename")
    content_type: str = Field(
        default="application/pdf",
        description="MIME type of the generated report",
    )
    message: str = Field(
        default="Report generated successfully.",
        description="Status message",
    )
