"""OpenAI-powered transaction parsing."""

from typing import Dict, Optional
from openai import OpenAI

from whatstax.config import settings


class TransactionParser:
    """Parse natural language transactions using OpenAI."""

    def __init__(self):
        """Initialize OpenAI client."""
        self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
        self.model = settings.OPENAI_MODEL

    def parse_transaction(self, message: str) -> Optional[Dict]:
        """
        Parse a natural language message into structured transaction data.
        
        Args:
            message: User's natural language message
            
        Returns:
            Dictionary with amount, category, type, and deductibility
            Returns None if message is not a transaction
            
        Example:
            Input: "Just paid 20k for office internet"
            Output: {
                "amount": 20000,
                "category": "Utilities",
                "type": "expense",
                "is_deductible": true
            }
        """
        # TODO: Implement OpenAI structured extraction
        # TODO: Use system prompt for tax context
        # TODO: Validate JSON response
        # TODO: Handle edge cases
        
        return None

    def _get_system_prompt(self) -> str:
        """Get the system prompt for transaction parsing."""
        return """You are a tax assistant for Nigerian businesses.
Extract transaction details from user messages.
Determine if expenses are legitimate business expenses deductible under Nigerian tax law.
Return ONLY valid JSON with: amount, category, type (income/expense), is_deductible.
If the message is not a transaction, return null."""
