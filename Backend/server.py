from fastapi import FastAPI, Request, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from backend.config import settings
from backend.supabase_client import SupabaseClient
from backend.jira_integration import JiraClient
from backend.classify_and_route import classify_message
from backend.logger import get_logger
import uvicorn

logger = get_logger(__name__)

app = FastAPI(title="AI SOT Platform Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 프로덕션에서는 환경변수로 제한 필요
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

supabase_client = SupabaseClient()
jira_client = JiraClient()

class TicketRequest(BaseModel):
    slack_user: str
    message: str

@app.post("/sot-create")
async def create_ticket(req: TicketRequest):
    try:
        logger.info(f"New ticket request message: {req.message}")
        category, priority = classify_message(req.message)

        ticket_data = {
            "slack_user": req.slack_user,
            "message": req.message,
            "category": category,
            "priority": priority,
            "status": "open",
        }

        ticket = supabase_client.insert_ticket(ticket_data)
        if not ticket:
            raise HTTPException(status_code=500, detail="Failed to create ticket in DB")

        # Jira 티켓 생성 (옵션)
        if jira_client.is_configured():
            jira_issue_key = jira_client.create_issue(ticket)
            ticket["jira_issue_key"] = jira_issue_key
        
        return {"success": True, "ticket": ticket}
    except Exception as e:
        logger.error(f"Failed to create ticket: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/sot-status")
async def tickets_status():
    try:
        tickets = supabase_client.get_tickets(limit=100)
        return {"success": True, "tickets": tickets}
    except Exception as e:
        logger.error(f"Failed to fetch tickets: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    return {"status": "ok"}

if __name__ == "__main__":
    uvicorn.run("backend.server:app", host="0.0.0.0", port=settings.backend_port, reload=True)
