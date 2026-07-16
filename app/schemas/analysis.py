"""
Analysis schemas — request/response models for ATS analysis.

Pydantic v2 models for representing ATS scoring results,
score breakdowns, and improvement suggestions.
"""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class ScoreBreakdown(BaseModel):
    """Per-category ATS score breakdown."""

    model_config = ConfigDict(frozen=True)

    category: str = Field(..., description="Scoring category name")
    score: float = Field(..., ge=0, le=100, description="Category score (0-100)")
    max_score: float = Field(default=100, description="Maximum possible score")
    feedback: str = Field(default="", description="Category-specific feedback")


class SuggestionItem(BaseModel):
    """A single improvement suggestion."""

    model_config = ConfigDict(frozen=True)

    category: str = Field(..., description="Related scoring category")
    priority: str = Field(
        default="medium",
        description="Priority level: high, medium, low",
    )
    suggestion: str = Field(..., description="Actionable improvement suggestion")


class AnalysisRequest(BaseModel):
    """Request model for resume analysis (used with JSON body, not file upload)."""

    model_config = ConfigDict(from_attributes=True)

    job_description: str | None = Field(
        default=None,
        description="Optional job description for targeted analysis",
    )


class AnalysisResponse(BaseModel):
    """Response model for ATS analysis results."""

    model_config = ConfigDict(from_attributes=True)

    overall_score: float = Field(..., ge=0, le=100, description="Overall ATS score")
    breakdown: list[ScoreBreakdown] = Field(
        default_factory=list,
        description="Per-category score breakdown",
    )
    suggestions: list[SuggestionItem] = Field(
        default_factory=list,
        description="Improvement suggestions",
    )
    job_match_score: float | None = Field(
        default=None,
        ge=0,
        le=100,
        description="JD match score (only when JD is provided)",
    )
    summary: str = Field(default="", description="AI-generated analysis summary")
