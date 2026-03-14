"""Supabase client initialization."""

from supabase import create_client, Client

from whatstax.config import settings


def get_supabase_client() -> Client:
    """
    Create and return a Supabase client instance.
    
    Returns:
        Configured Supabase client
    """
    return create_client(settings.SUPABASE_URL, settings.SUPABASE_KEY)
