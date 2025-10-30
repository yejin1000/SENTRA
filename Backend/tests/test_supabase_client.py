import pytest
from backend.supabase_client import SupabaseClient

def test_supabase_connection():
    client = SupabaseClient()
    tickets = client.get_tickets(1)
    assert type(tickets) is list
