"""
Integration tests for the resume upload and analysis API endpoint.
"""

import io
from fastapi.testclient import TestClient
from reportlab.pdfgen import canvas
import docx


# ── Helper functions to build test documents ────────────────────────────────

def _create_test_pdf_bytes() -> bytes:
    """Generate a minimal valid PDF in memory."""
    buf = io.BytesIO()
    c = canvas.Canvas(buf)
    c.drawString(100, 750, "Jane Doe")
    c.drawString(100, 730, "jane.doe@example.com | 555-019-9999")
    c.drawString(100, 710, "linkedin.com/in/janedoe")
    c.drawString(100, 680, "SUMMARY")
    c.drawString(100, 660, "Experienced developer with Python, SQL, and FastAPI.")
    c.drawString(100, 630, "EDUCATION")
    c.drawString(100, 610, "BS Computer Science")
    c.save()
    return buf.getvalue()


def _create_test_docx_bytes() -> bytes:
    """Generate a minimal valid DOCX in memory."""
    buf = io.BytesIO()
    doc = docx.Document()
    doc.add_paragraph("Jane Doe")
    doc.add_paragraph("jane.doe@example.com | 555-019-9999")
    doc.add_paragraph("linkedin.com/in/janedoe")
    doc.add_heading("SUMMARY", level=1)
    doc.add_paragraph("Experienced developer with Python, SQL, and FastAPI.")
    doc.add_heading("EDUCATION", level=1)
    doc.add_paragraph("BS Computer Science")
    doc.save(buf)
    return buf.getvalue()


# ── API Endpoint Test Cases ──────────────────────────────────────────────────

def test_upload_pdf_success(client: TestClient) -> None:
    pdf_bytes = _create_test_pdf_bytes()
    response = client.post(
        "/api/v1/analyze/upload",
        files={"resume": ("resume.pdf", pdf_bytes, "application/pdf")}
    )
    assert response.status_code == 200
    data = response.json()
    
    # Check structures match ResumeParseResponse Pydantic schema
    assert "personal_info" in data
    assert data["personal_info"]["name"] == "Jane Doe"
    assert data["personal_info"]["email"] == "jane.doe@example.com"
    assert data["personal_info"]["phone"] == "555-019-9999"
    assert data["personal_info"]["linkedin"] == "linkedin.com/in/janedoe"
    
    assert data["summary"] == "Experienced developer with Python, SQL, and FastAPI."
    assert data["education"] == ["BS Computer Science"]
    
    # Predefined skill matching checks
    assert "Python" in data["skills"]
    assert "SQL" in data["skills"]
    assert "FastAPI" in data["skills"]


def test_upload_docx_success(client: TestClient) -> None:
    docx_bytes = _create_test_docx_bytes()
    response = client.post(
        "/api/v1/analyze/upload",
        files={
            "resume": (
                "resume.docx", 
                docx_bytes, 
                "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
            )
        }
    )
    assert response.status_code == 200
    data = response.json()
    
    assert data["personal_info"]["name"] == "Jane Doe"
    assert data["personal_info"]["email"] == "jane.doe@example.com"
    assert "Python" in data["skills"]


def test_upload_invalid_extension(client: TestClient) -> None:
    response = client.post(
        "/api/v1/analyze/upload",
        files={"resume": ("resume.txt", b"plain text content", "text/plain")}
    )
    assert response.status_code == 415
    assert "is not supported" in response.json()["detail"]


def test_upload_too_large(client: TestClient) -> None:
    # 11 MB of dummy data
    large_data = b"0" * (11 * 1024 * 1024)
    response = client.post(
        "/api/v1/analyze/upload",
        files={"resume": ("resume.pdf", large_data, "application/pdf")}
    )
    assert response.status_code == 413
    assert "exceeds" in response.json()["detail"]


def test_upload_empty_file(client: TestClient) -> None:
    response = client.post(
        "/api/v1/analyze/upload",
        files={"resume": ("resume.pdf", b"", "application/pdf")}
    )
    assert response.status_code == 400
    assert "empty" in response.json()["detail"]


def test_upload_corrupted_pdf(client: TestClient) -> None:
    # Send random corrupted bytes with a PDF extension and MIME type
    response = client.post(
        "/api/v1/analyze/upload",
        files={"resume": ("resume.pdf", b"this is not a valid pdf", "application/pdf")}
    )
    assert response.status_code == 422
    assert "Failed to parse PDF" in response.json()["detail"] or "corrupted" in response.json()["detail"].lower()


def test_upload_corrupted_docx(client: TestClient) -> None:
    # Send random corrupted bytes with a DOCX extension and MIME type
    response = client.post(
        "/api/v1/analyze/upload",
        files={
            "resume": (
                "resume.docx", 
                b"this is not a valid docx", 
                "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
            )
        }
    )
    assert response.status_code == 422
    assert "Failed to parse DOCX" in response.json()["detail"] or "corrupted" in response.json()["detail"].lower()
