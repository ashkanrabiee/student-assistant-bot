"""Application configuration via pydantic-settings."""

from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )

    # Telegram
    bot_token: str = ""

    # Database
    database_url: str = ""
    postgres_user: str = "student_bot"
    postgres_password: str = "secure_password_here"
    postgres_db: str = "student_bot_db"
    postgres_host: str = "localhost"
    postgres_port: int = 5432

    @property
    def effective_database_url(self) -> str:
        if self.database_url:
            return self.database_url
        return (
            f"postgresql+asyncpg://{self.postgres_user}:{self.postgres_password}"
            f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"
        )

    @property
    def sync_database_url(self) -> str:
        if self.database_url:
            return self.database_url.replace("+asyncpg", "")
        return (
            f"postgresql://{self.postgres_user}:{self.postgres_password}"
            f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"
        )

    # Redis
    redis_host: str = "localhost"
    redis_port: int = 6379
    redis_db: int = 0

    @property
    def redis_url(self) -> str:
        return f"redis://{self.redis_host}:{self.redis_port}/{self.redis_db}"

    # AI Provider (OpenRouter)
    ai_api_key: str = ""
    ai_base_url: str = "https://openrouter.ai/api/v1"
    ai_model: str = "meta-llama/llama-3-8b-instruct:free"

    # Admin
    admin_ids_str: str = ""

    @property
    def admin_ids(self) -> list[int]:
        if not self.admin_ids_str:
            return []
        return [int(x.strip()) for x in self.admin_ids_str.split(",") if x.strip()]

    # Bot settings
    reminder_minutes_before_class: int = 15
    daily_summary_hour: int = 6
    daily_summary_minute: int = 0
    timezone: str = "Asia/Tehran"

    # File storage
    upload_dir: str = "./uploads"
    max_file_size_mb: int = 20

    # Rate limiting
    rate_limit_messages: int = 20
    rate_limit_period: int = 60

    @property
    def upload_path(self) -> Path:
        path = Path(self.upload_dir)
        path.mkdir(parents=True, exist_ok=True)
        return path


@lru_cache
def get_settings() -> Settings:
    return Settings()
