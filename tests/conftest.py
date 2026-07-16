"""
Shared pytest fixtures.

Provides a test client and a test database session for integration tests.
"""

import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture()
def client() -> TestClient:
    """Yield a FastAPI test client."""
    with TestClient(app) as c:
        yield c
