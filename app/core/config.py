"""
ShopSight AI
Central Configuration Management
"""

from pathlib import Path
from functools import lru_cache

try:
    from pydantic_settings import (
        BaseSettings,
        SettingsConfigDict
    )
except ModuleNotFoundError:
    import os

    class BaseSettings:
        def __init__(self):
            for field, default in self.__class__.__dict__.items():
                if field.startswith("_") or field == "model_config":
                    continue

                if callable(default):
                    continue

                env_value = os.getenv(field)
                value = default

                if env_value is not None:
                    if isinstance(default, bool):
                        value = env_value.lower() in {
                            "1",
                            "true",
                            "yes",
                            "on",
                        }
                    elif isinstance(default, int):
                        value = int(env_value)
                    elif isinstance(default, float):
                        value = float(env_value)
                    else:
                        value = env_value

                setattr(self, field, value)

    def SettingsConfigDict(**kwargs):
        return kwargs


# ==========================================================
# PROJECT PATHS
# ==========================================================

BASE_DIR = Path(__file__).resolve().parent.parent.parent

DATA_DIR = BASE_DIR / "data"

EXPORT_DIR = DATA_DIR / "exports"

LOG_DIR = BASE_DIR / "logs"

DATA_DIR.mkdir(exist_ok=True)

EXPORT_DIR.mkdir(
    parents=True,
    exist_ok=True
)

LOG_DIR.mkdir(
    parents=True,
    exist_ok=True
)


# ==========================================================
# SETTINGS
# ==========================================================

class Settings(BaseSettings):

    # ======================================================
    # APPLICATION
    # ======================================================

    APP_NAME: str = "ShopSight AI"

    APP_VERSION: str = "2.0.0"

    DEBUG: bool = True

    ENVIRONMENT: str = "development"

    # ======================================================
    # DATABASE
    # ======================================================

    DATABASE_URL: str = (
        "sqlite:///./shopsight.db"
    )

    DATABASE_ECHO: bool = False

    # ======================================================
    # API
    # ======================================================

    API_HOST: str = "0.0.0.0"

    API_PORT: int = 8000

    API_PREFIX: str = "/api"

    # ======================================================
    # SECURITY
    # ======================================================

    SECRET_KEY: str = (
        "replace_this_secret_key"
    )

    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    JWT_ALGORITHM: str = "HS256"

    # ======================================================
    # SCRAPER
    # ======================================================

    SCRAPER_TIMEOUT: int = 20

    SCRAPER_RETRIES: int = 5

    SCRAPER_DELAY_MIN: float = 1.0

    SCRAPER_DELAY_MAX: float = 3.0

    USER_AGENT_ROTATION: bool = True

    # ======================================================
    # SCHEDULER
    # ======================================================

    ENABLE_SCHEDULER: bool = True

    SCHEDULER_TIMEZONE: str = (
        "Asia/Kolkata"
    )

    # ======================================================
    # EXPORTS
    # ======================================================

    EXPORT_DIRECTORY: str = str(
        EXPORT_DIR
    )

    # ======================================================
    # DASHBOARD
    # ======================================================

    DASHBOARD_TITLE: str = (
        "ShopSight AI Dashboard"
    )

    DASHBOARD_THEME: str = "dark"

    # ======================================================
    # LOGGING
    # ======================================================

    LOG_LEVEL: str = "INFO"

    LOG_DIRECTORY: str = str(
        LOG_DIR
    )

    # ======================================================
    # FASTAPI
    # ======================================================

    CORS_ORIGINS: list[str] = [
        "*"
    ]

    # ======================================================
    # REPORTS
    # ======================================================

    MAX_EXPORT_ROWS: int = 50000

    # ======================================================
    # PYDANTIC CONFIG
    # ======================================================

    model_config = SettingsConfigDict(

        env_file=".env",

        env_file_encoding="utf-8",

        extra="ignore"
    )


# ==========================================================
# SETTINGS INSTANCE
# ==========================================================

@lru_cache
def get_settings():

    return Settings()


settings = get_settings()
