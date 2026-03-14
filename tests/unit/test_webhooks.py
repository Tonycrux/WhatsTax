"""Unit tests for Twilio webhook handler."""

import pytest
from fastapi.testclient import TestClient


def test_twilio_webhook_responds_200(client: TestClient):
    """Test that Twilio webhook returns 200 OK."""
    response = client.post(
        "/webhooks/twilio",
        data={"From": "whatsapp:+2348012345678", "Body": "Hello"},
    )
    assert response.status_code == 200


def test_twilio_webhook_returns_text(client: TestClient):
    """Test that Twilio webhook returns plain text response."""
    response = client.post(
        "/webhooks/twilio",
        data={"From": "whatsapp:+2348012345678", "Body": "Hello"},
    )
    assert "text/plain" in response.headers["content-type"]
