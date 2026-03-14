"""Unit tests for tax calculation engine."""

import pytest
from decimal import Decimal

from whatstax.tax_engine import TaxCalculator


class TestRentRelief:
    """Test rent relief calculations."""

    def test_rent_relief_calculation(self):
        """Test rent relief calculation logic."""
        calculator = TaxCalculator()
        annual_rent = Decimal("1_200_000")
        relief = calculator.calculate_rent_relief(annual_rent)
        
        # TODO: Assert expected relief amount when implementation is complete
        assert relief is not None


class TestTaxCalculation:
    """Test tax calculations per NTA 2025."""

    def test_calculate_monthly_tax(self):
        """Test monthly tax calculation."""
        calculator = TaxCalculator()
        result = calculator.calculate_monthly_tax(
            gross_income=Decimal("500000"),
            pension_monthly=Decimal("40000"),
            nhf_monthly=Decimal("12500"),
            rent_relief_monthly=Decimal("20000"),
        )
        
        # TODO: Assert expected values when implementation is complete
        assert result is not None
        assert "gross_income" in result
        assert "taxable_income" in result
