import os
from typing import Dict, List, Optional
from supabase import create_client, Client
from backend.logger import get_logger

logger = get_logger(__name__)

class SupabaseClient:
    def __init__(self):
        self.url = os.getenv("SUPABASE_URL")
        self.key = os.getenv("SUPABASE_KEY")

        if not self.url or not self.key:
            raise ValueError("SUPABASE_URL and SUPABASE_KEY must be set in environment")

        try:
            self.client: Client = create_client(self.url, self.key)
            logger.info("Supabase client initialized")
        except Exception as e:
            logger.error(f"Failed to initialize Supabase client: {e}")
            raise

    def insert_ticket(self, ticket_data: Dict) -> Optional[Dict]:
        try:
            res = self.client.table("tickets").insert(ticket_data).execute()
            logger.info(f"Inserted ticket with id: {res.data[0]['id']}")
            return res.data[0]
        except Exception as e:
            logger.error(f"Failed to insert ticket: {e}")
            return None

    def get_tickets(self, limit: int = 100) -> List[Dict]:
        try:
            res = self.client.table("tickets").select("*").order("created_at", desc=True).limit(limit).execute()
            logger.info(f"Fetched {len(res.data)} tickets")
            return res.data
        except Exception as e:
            logger.error(f"Failed to get tickets: {e}")
            return []

if __name__ == "__main__":
    import sys
    if "--test" in sys.argv:
        client = SupabaseClient()
        tickets = client.get_tickets(5)
        print(f"Testing Supabase connection: retrieved {len(tickets)} tickets.")
