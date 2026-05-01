"""FlowAPI — Application configuration."""

from dataclasses import dataclass


@dataclass
class Settings:
    APP_NAME: str = "FlowAPI"
    VERSION: str = "0.1.0"
    DATABASE_URL: str = "sqlite:///./flowapi.db"
    SECRET_KEY: str = "dev-secret-key-change-in-production"
    RATE_LIMIT_DEFAULT: int = 100  # requests per minute
    API_KEY_LENGTH: int = 32

settings = Settings()
