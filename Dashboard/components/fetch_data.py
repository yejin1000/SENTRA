from supabase import create_client
import os

def fetch_tickets(limit=500):
    url = os.getenv('SUPABASE_URL')
    key = os.getenv('SUPABASE_KEY')
    supabase = create_client(url, key)
    response = supabase.table('tickets').select('*').order('created_at', desc=True).limit(limit).execute()
    data = response.data if response.data else []
    return data
