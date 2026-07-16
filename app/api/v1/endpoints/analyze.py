"""
Resume analysis endpoints.

Thin API layer — validates input, calls services, returns response.
No business logic here.
"""

from __future__ import annotations

import logging

from fastapi import APIRouter, Depends, File, UploadFile

from app.api.deps import get_resume_service, validate_upload_file
from app.schemas.resume import ResumeParseResponse
from app.services.resume_service import ResumeService

logger = logging.getLogger(__name__)
router = APIRouter()


@router.post(
    "/upload",
    response_model=ResumeParseResponse,
    status_code=200,
    summary="Upload and parse resume",
    description="Upload a PDF or DOCX resume, validate its contents, extract text, sections, personal info, and skills.",
)
async def upload_resume(
    resume: UploadFile = File(..., description="The PDF or DOCX resume file"),
    resume_service: ResumeService = Depends(get_resume_service),
) -> ResumeParseResponse:
    """Validate, parse and structure the uploaded resume document."""
    logger.info("API: Resume upload started")
    
    # 1. Perform file validations and extract raw data
    file_bytes, filename = await validate_upload_file(resume)
    
    # 2. Invoke ResumeService to parse the resume
    try:
        parsed_result = resume_service.parse_resume(file_bytes, filename)
        logger.info("API: Resume upload and parsing completed successfully for: %s", filename)
        return ResumeParseResponse(**parsed_result)
    except Exception as e:
        logger.error("API: Resume parsing failed for file: %s. Error: %s", filename, str(e), exc_info=True)
        raise e
