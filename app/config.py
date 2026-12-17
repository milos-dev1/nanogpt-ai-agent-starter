"""Centralized settings loaded from environment variables or .env."""
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    nanogpt_api_key: str = ""
    nanogpt_model: str = ""
    nanogpt_base_url: str = "https://api.nano-gpt.com/api/v1"
    agent_max_steps: int = 4

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
