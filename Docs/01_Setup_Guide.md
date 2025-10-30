# Setup Guide

1. Clone repository
2. Copy .env.example to .env and fill all required keys
3. Set up Supabase project with tickets table (see docs/02_Cloud_Deployment.md)
4. Install dependencies:
   - Backend: `pip install -r backend/requirements.txt`
   - Dashboard: `pip install -r dashboard/requirements.txt`
5. Run locally with `make run` or use Docker Compose
6. Test with `make test`
