"""Unit tests for session management."""

import pytest

from whatstax.session import SessionManager


def test_session_manager_initialization():
    """Test session manager initializes."""
    session_manager = SessionManager()
    assert session_manager is not None


def test_session_manager_has_required_methods():
    """Test session manager has required methods."""
    session_manager = SessionManager()
    assert hasattr(session_manager, "get_state")
    assert hasattr(session_manager, "set_state")
    assert hasattr(session_manager, "clear_state")
