"""Tax calculation logic per NTA 2025 standards."""

from typing import Dict, List
from decimal import Decimal

from whatstax.tax_engine.constants import (
    TAX_BANDS,
    RENT_RELIEF_RATE,
    RENT_RELIEF_CAP_MONTHLY,
)


class TaxCalculator:
    """Calculate tax liability according to NTA 2025."""

    @staticmethod
    def calculate_rent_relief(annual_rent: Decimal) -> Decimal:
        """
        Calculate monthly rent relief per NTA 2025.
        
        Args:
            annual_rent: Total annual rent paid
            
        Returns:
            Monthly rent relief amount
        """
        annual_relief = min(
            Decimal(str(RENT_RELIEF_RATE)) * annual_rent,
            Decimal(str(RENT_RELIEF_CAP_MONTHLY * 12))
        )
        return annual_relief / 12

    @staticmethod
    def calculate_monthly_tax(
        gross_income: Decimal,
        pension_monthly: Decimal,
        nhf_monthly: Decimal,
        rent_relief_monthly: Decimal,
    ) -> Dict:
        """
        Calculate monthly tax liability using NTA 2025 progressive bands.
        
        Args:
            gross_income: Total monthly gross income
            pension_monthly: Monthly pension contribution
            nhf_monthly: Monthly NHF contribution
            rent_relief_monthly: Monthly rent relief
            
        Returns:
            Dictionary containing tax breakdown
        """
        # TODO: Implement progressive tax calculation
        # TODO: Apply NTA 2025 bands
        # TODO: Return detailed breakdown
        
        total_deductions = pension_monthly + nhf_monthly + rent_relief_monthly
        taxable_income = gross_income - total_deductions
        
        return {
            "gross_income": gross_income,
            "total_deductions": total_deductions,
            "taxable_income": taxable_income,
            "tax_payable": Decimal("0"),  # Placeholder
            "net_income": gross_income,  # Placeholder
            "band_breakdown": [],  # Placeholder
        }

    @staticmethod
    def format_tax_report(calculation: Dict) -> str:
        """
        Format tax calculation into WhatsApp-friendly report.
        
        Args:
            calculation: Tax calculation dictionary
            
        Returns:
            Formatted tax report string
        """
        # TODO: Implement report formatting matching specs
        return "Tax Report Placeholder"
