"""Tax bands, rates, and constants per NTA 2025."""

from typing import List, Tuple

# NTA 2025 Tax Bands (Annual and Monthly)
# Format: (upper_limit_annual, upper_limit_monthly, rate)
TAX_BANDS: List[Tuple[int, int, float]] = [
    (800_000, 66_667, 0.00),      # First ₦800k - Tax Free
    (3_000_000, 250_000, 0.15),    # Next ₦2.2m (cumulative: ₦3m)
    (12_000_000, 1_000_000, 0.18), # Next ₦9m (cumulative: ₦12m)
    (25_000_000, 2_083_333, 0.21), # Next ₦13m (cumulative: ₦25m)
    (50_000_000, 4_166_667, 0.23), # Next ₦25m (cumulative: ₦50m)
    (float('inf'), float('inf'), 0.25),  # Above ₦50m
]

# Rent Relief (NTA 2025)
RENT_RELIEF_RATE = 0.20  # 20% of annual rent
RENT_RELIEF_CAP = 500_000  # Maximum annual relief: ₦500,000
RENT_RELIEF_CAP_MONTHLY = RENT_RELIEF_CAP / 12

# Mandatory Deductions
MIN_PENSION_RATE = 0.08  # Minimum 8% pension contribution
NHF_RATE = 0.025  # 2.5% National Housing Fund
