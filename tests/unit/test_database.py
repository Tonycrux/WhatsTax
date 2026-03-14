"""Unit tests for database models."""

import pytest
from decimal import Decimal
from uuid import uuid4

from whatstax.database.models import Profile, Transaction


def test_profile_model_creation():
    """Test Profile model can be created."""
    profile = Profile(
        phone_number="whatsapp:+2348012345678",
        full_name="Test User",
    )
    assert profile.phone_number == "whatsapp:+2348012345678"
    assert profile.full_name == "Test User"


def test_transaction_model_creation():
    """Test Transaction model creation."""
    transaction = Transaction(
        user_id=uuid4(),
        amount=Decimal("20000"),
        category="Utilities",
        entry_type="expense",
        is_deductible=True,
    )
    
    assert transaction.amount == Decimal("20000")
    assert transaction.entry_type == "expense"
    assert transaction.is_deductible is True
