import pytest
from backend.slack_bot import app
from fastapi.testclient import TestClient

client = TestClient(app)

def test_sot_create_command():
    # 테스트로 슬랙 커맨드 시뮬레이션 (간단 예시)
    response = client.post("/slack/events", json={
        "token": "test_token",
        "type": "url_verification",
        "challenge": "test_challenge"
    })
    assert response.status_code == 200
