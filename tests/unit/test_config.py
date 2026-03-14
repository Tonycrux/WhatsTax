"""Unit tests for configuration management."""

import pytest

from whatstax.config import settings


def test_settings_exist():
    """Test that settings object exists."""
    assert settings is not None


def test_required_settings():
    """Test that required settings are defined."""
    # These should exist even if not populated
    assert hasattr(settings, "ENVIRONMENT")
    assert hasattr(settings, "DEBUG")
    assert hasattr(settings, "TWILIO_ACCOUNT_SID")
    assert hasattr(settings, "OPENAI_API_KEY")
    assert hasattr(settings, "SUPABASE_URL")
    assert hasattr(settings, "REDIS_URL")
