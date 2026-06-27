"""
ShopSight AI
Centralized Logging Utility
"""

import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path


# ==========================================================
# LOG DIRECTORY
# ==========================================================

LOG_DIR = Path("logs")

LOG_DIR.mkdir(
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

DATE_FORMAT = (
    "%Y-%m-%d %H:%M:%S"
)

FORMATTER = logging.Formatter(
    LOG_FORMAT,
    DATE_FORMAT
)


# ==========================================================
# HANDLERS
# ==========================================================

def create_console_handler():

    handler = logging.StreamHandler()

    handler.setFormatter(
        FORMATTER
    )

    return handler


def create_file_handler(
    filename: str
):

    handler = RotatingFileHandler(

        LOG_DIR / filename,

        maxBytes=10 * 1024 * 1024,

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
    name: str,
    log_file: str = "application.log"
):

    logger = logging.getLogger(
        name
    )

    if logger.handlers:
        return logger

    logger.setLevel(
        logging.INFO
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

scraper_logger = get_logger(
    "shopsight.scraper",
    "scraper.log"
)

database_logger = get_logger(
    "shopsight.database",
    "database.log"
)

analytics_logger = get_logger(
    "shopsight.analytics",
    "analytics.log"
)

api_logger = get_logger(
    "shopsight.api",
    "api.log"
)

export_logger = get_logger(
    "shopsight.export",
    "export.log"
)


# ==========================================================
# EXCEPTION LOGGER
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
# STARTUP MESSAGE
# ==========================================================

app_logger.info(
    "ShopSight AI Logger Initialized"
)