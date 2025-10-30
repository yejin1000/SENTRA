import os
from jira import JIRA
from backend.logger import get_logger

logger = get_logger(__name__)

class JiraClient:
    def __init__(self):
        self.jira_url = os.getenv("JIRA_URL")
        self.jira_user = os.getenv("JIRA_USER")
        self.jira_token = os.getenv("JIRA_TOKEN")
        self.project_key = os.getenv("JIRA_PROJECT_KEY")
        self.jira = None
        if self.is_configured():
            try:
                options = {'server': self.jira_url}
                self.jira = JIRA(options, basic_auth=(self.jira_user, self.jira_token))
                logger.info("Connected to Jira successfully")
            except Exception as e:
                logger.error(f"Failed to connect to Jira: {e}")

    def is_configured(self) -> bool:
        return all([self.jira_url, self.jira_user, self.jira_token, self.project_key])

    def create_issue(self, ticket: dict) -> str:
        if not self.jira:
            logger.warning("Jira client is not configured")
            return ""
        summary = ticket.get("message", "No Summary")[:255]
        description = f"Created by {ticket.get('slack_user')}.\nCategory: {ticket.get('category')}\nPriority: {ticket.get('priority')}\n\nFull message:\n{ticket.get('message')}"
        try:
            issue_dict = {
                'project': {'key': self.project_key},
                'summary': summary,
                'description': description,
                'issuetype': {'name': 'Task'},
            }
            new_issue = self.jira.create_issue(fields=issue_dict)
            logger.info(f"Created Jira issue {new_issue.key}")
            return new_issue.key
        except Exception as e:
            logger.error(f"Failed to create Jira issue: {e}")
            return ""
