from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application configuration loaded from environment variables."""

    DATABASE_URL: str = "postgresql+psycopg2://app:app@db:5432/blog"
    APP_PORT: int = 8000

    class Config:
        env_file = ".env"


settings = Settings()
