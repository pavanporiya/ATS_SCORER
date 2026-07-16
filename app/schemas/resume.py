"""
Resume schemas — request/response models for resume data.

Pydantic v2 models for representing parsed resume content
and upload responses.
"""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class PersonalInfo(BaseModel):
    """Represents candidate contact details and identity information."""

    model_config = ConfigDict(from_attributes=True)

    name: str | None = Field(default=None, description="Full Name of the candidate")
    email: str | None = Field(default=None, description="Email address")
    phone: str | None = Field(default=None, description="Phone number")
    linkedin: str | None = Field(default=None, description="LinkedIn profile URL")
    github: str | None = Field(default=None, description="GitHub profile URL")
    portfolio: str | None = Field(default=None, description="Portfolio or personal website URL")


class ResumeParseResponse(BaseModel):
    """Response model for the structured resume data output from the parser."""

    model_config = ConfigDict(from_attributes=True)

    personal_info: PersonalInfo = Field(..., description="Extracted personal/contact info")
    summary: str | None = Field(default=None, description="Cleaned career summary/objective section")
    education: list[str] | None = Field(default=None, description="List of lines in the Education section")
    experience: list[str] | None = Field(default=None, description="List of lines in the Experience section")
    projects: list[str] | None = Field(default=None, description="List of lines in the Projects section")
    skills: list[str] = Field(default_factory=list, description="Extracted sorted list of matched skills")
    certifications: list[str] | None = Field(default=None, description="List of lines in the Certifications section")
    achievements: list[str] | None = Field(default=None, description="List of lines in the Achievements section")
    languages: list[str] | None = Field(default=None, description="List of lines in the Languages section")
    raw_text: str = Field(..., description="Complete cleaned raw text content extracted from the resume")
