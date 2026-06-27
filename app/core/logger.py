"""
ShopSight AI
Centralized Logging System
"""

import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

from app.core.config import settings


# ==========================================================
# LOG DIRECTORY
# ==========================================================

LOG_DIR = Path(settings.LOG_DIRECTORY)

LOG_DIR.mkdir(
    parents=True,
    exist_ok=True
)


# ==========================================================
# LOG FORMAT
# ==========================================================

LOG_FORMAT = (
    "%(asctime)s | "
    "%(levelname)-8s | "
    "%(name)s | "
    "%(filename)s:%(lineno)d | "
    "%(message)s"
)

DATE_FORMAT = "%Y-%m-%d %H:%M:%S"

FORMATTER = logging.Formatter(
    LOG_FORMAT,
    DATE_FORMAT
)


# ==========================================================
# CONSOLE HANDLER
# ==========================================================

def create_console_handler():

    handler = logging.StreamHandler()

    handler.setFormatter(
        FORMATTER
    )

    return handler


# ==========================================================
# FILE HANDLER
# ==========================================================

def create_file_handler(
    filename: str
):

    handler = RotatingFileHandler(

        LOG_DIR / filename,

        maxBytes=10 * 1024 * 1024,  # 10 MB

        backupCount=5,

        encoding="utf-8"
    )

    handler.setFormatter(
        FORMATTER
    )

    return handler


# ==========================================================
# LOGGER FACTORY
# ==========================================================

def get_logger(
    logger_name: str,
    log_file: str
):

    logger = logging.getLogger(
        logger_name
    )

    if logger.handlers:
        return logger

    logger.setLevel(
        getattr(
            logging,
            settings.LOG_LEVEL.upper()
        )
    )

    logger.addHandler(
        create_console_handler()
    )

    logger.addHandler(
        create_file_handler(
            log_file
        )
    )

    logger.propagate = False

    return logger


# ==========================================================
# APPLICATION LOGGERS
# ==========================================================

app_logger = get_logger(
    "shopsight.app",
    "application.log"
)

api_logger = get_logger(
    "shopsight.api",
    "api.log"
)

db_logger = get_logger(
    "shopsight.database",
    "database.log"
)

scraper_logger = get_logger(
    "shopsight.scraper",
    "scraper.log"
)

analytics_logger = get_logger(
    "shopsight.analytics",
    "analytics.log"
)

export_logger = get_logger(
    "shopsight.export",
    "export.log"
)

security_logger = get_logger(
    "shopsight.security",
    "security.log"
)


# ==========================================================
# HELPER FUNCTIONS
# ==========================================================

def log_exception(
    logger,
    exception,
    context=""
):

    logger.exception(
        f"{context} | {str(exception)}"
    )


# ==========================================================
# STARTUP LOG
# ==========================================================

app_logger.info(
    "ShopSight AI Logger Initialized"
)