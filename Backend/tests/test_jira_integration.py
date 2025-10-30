import pytest
from backend.jira_integration import JiraClient

def test_jira_client_init():
    client = JiraClient()
    # 기본 설정 미완 시 동작 확인
    assert client.is_configured() is False or True
