import os
import logging
from slack_bolt import App
from slack_bolt.adapter.fastapi import SlackRequestHandler
from fastapi import FastAPI, Request
from backend.supabase_client import SupabaseClient
from backend.classify_and_route import classify_message
from backend.logger import get_logger

logger = get_logger(__name__)

app = App(
    token=os.getenv("SLACK_BOT_TOKEN"),
    signing_secret=os.getenv("SLACK_SIGNING_SECRET")
)

supabase_client = SupabaseClient()

@app.command("/sot-create")
def handle_sot_create(ack, body, say):
    ack()
    user_id = body['user_id']
    text = body.get('text', '')
    logger.info(f"Received /sot-create from user {user_id}: {text}")

    category, priority = classify_message(text)
    ticket_data = {
        "slack_user": user_id,
        "message": text,
        "category": category,
        "priority": priority,
        "status": "open"
    }
    ticket = supabase_client.insert_ticket(ticket_data)
    if ticket:
        say(f"티켓이 생성되었습니다! 카테고리: {category}, 우선순위: {priority}")
    else:
        say("티켓 생성에 실패했습니다. 다시 시도해주세요.")

handler = SlackRequestHandler(app)
fastapi_app = FastAPI()

@fastapi_app.post("/slack/events")
async def endpoint(req: Request):
    return await handler.handle(req)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(fastapi_app, host="0.0.0.0", port=3000)
