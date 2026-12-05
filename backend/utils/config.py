
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "Student Career Intelligence Platform"
    DEBUG: bool = True

    DATABASE_URL: str = "sqlite:///./student_career.db"

    JWT_SECRET_KEY: str = "development-secret-change-this"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    AI_API_KEY: str | None = None

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
    )


settings = Settings()


# Prevent the known development secret from being used in production.
if not settings.DEBUG:
    if settings.JWT_SECRET_KEY == "development-secret-change-this":
        raise ValueError(
            "Set a secure JWT_SECRET_KEY in your production environment."
        )

    if len(settings.JWT_SECRET_KEY) < 32:
        raise ValueError(
            "JWT_SECRET_KEY must contain at least 32 characters."
        )
