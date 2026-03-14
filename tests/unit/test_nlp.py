"""Unit tests for NLP transaction parser."""

import pytest

from whatstax.nlp import TransactionParser


def test_parser_initialization():
    """Test that parser initializes correctly."""
    parser = TransactionParser()
    assert parser is not None
    assert parser.client is not None
    assert parser.model is not None


def test_parse_transaction_method_exists():
    """Test that parse_transaction method exists."""
    parser = TransactionParser()
    assert hasattr(parser, "parse_transaction")
    assert callable(parser.parse_transaction)
