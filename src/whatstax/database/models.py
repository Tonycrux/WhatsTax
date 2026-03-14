"""Database models (Pydantic schemas for Supabase tables)."""

from datetime import datetime
from typing import Optional
from uuid import UUID
from pydantic import BaseModel, EmailStr
from decimal import Decimal


class Profile(BaseModel):
    """User profile model matching Supabase profiles table."""

    id: Optional[UUID] = None
    phone_number: str
    full_name: Optional[str] = None
    email: Optional[EmailStr] = None
    annual_rent: Optional[Decimal] = None
    pension_monthly: Optional[Decimal] = None
    nhf_monthly: Optional[Decimal] = None
    onboarding_step: str = "WELCOME"
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None


class Transaction(BaseModel):
    """Transaction model matching Supabase transactions table."""

    id: Optional[UUID] = None
    user_id: UUID
    amount: Decimal
    category: str
    entry_type: str  # "income" or "expense"
    is_deductible: bool = False
    description: Optional[str] = None
    created_at: Optional[datetime] = None


class OnboardingState:
    """Onboarding flow states."""

    WELCOME = "WELCOME"
    RENT_STATUS = "RENT_STATUS"
    RENT_AMOUNT = "RENT_AMOUNT"
    DEDUCTIONS = "DEDUCTIONS"
    COMPLETED = "COMPLETED"
    IDLE = "IDLE"
