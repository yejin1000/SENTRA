from pydantic import BaseSettings

class Settings(BaseSettings):
    SUPABASE_URL: str
    SUPABASE_KEY: str
    SLACK_BOT_TOKEN: str
    SLACK_SIGNING_SECRET: str
    JIRA_URL: str = None
    JIRA_USER: str = None
    JIRA_TOKEN: str = None
    JIRA_PROJECT_KEY: str = None
    OPENAI_API_KEY: str = None
    ENVIRONMENT: str = "development"
    RATE_LIMIT: int = 60
    BACKEND_PORT: int = 8000
    DASHBOARD_PORT: int = 8501

    class Config:
        env_file = ".env"

settings = Settings()
