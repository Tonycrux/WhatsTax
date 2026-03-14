"""Pytest configuration and fixtures."""

import pytest
from fastapi.testclient import TestClient

from whatstax.main import app


@pytest.fixture
def client():
    """FastAPI test client fixture."""
    return TestClient(app)
