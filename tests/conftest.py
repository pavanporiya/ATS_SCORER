"""
Shared pytest fixtures.

Provides a test client for API integration tests.
"""

from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture()
def client() -> Generator[TestClient, None, None]:
    """Yield a FastAPI test client."""
    with TestClient(app) as c:
        yield c
