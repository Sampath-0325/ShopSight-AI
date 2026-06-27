"""
ShopSight AI
Application Launcher

Starts:
1. Database Initialization
2. Scheduler Service
3. FastAPI Backend
"""

import threading
import time
import uvicorn

from app.database.db import (
    initialize_database
)

from app.scraper.scheduler import (
    start_scheduler
)

from app.utils.logger import (
    app_logger
)


# ==========================================================
# DATABASE INITIALIZATION
# ==========================================================

def initialize():

    app_logger.info(
        "Initializing Database..."
    )

    initialize_database()

    app_logger.info(
        "Database Initialized Successfully"
    )


# ==========================================================
# SCHEDULER THREAD
# ==========================================================

def run_scheduler():

    try:

        app_logger.info(
            "Starting Scheduler..."
        )

        start_scheduler()

    except Exception as e:

        app_logger.error(
            f"Scheduler Error: {e}"
        )


# ==========================================================
# API SERVER
# ==========================================================

def run_api():

    app_logger.info(
        "Starting FastAPI Server..."
    )

    uvicorn.run(

        "app.api.main:app",

        host="0.0.0.0",

        port=8000,

        reload=False
    )


# ==========================================================
# HEALTH CHECK
# ==========================================================

def health_check():

    app_logger.info(
        "Running Health Check..."
    )

    return True


# ==========================================================
# MAIN
# ==========================================================

if __name__ == "__main__":

    app_logger.info(
        "=" * 60
    )

    app_logger.info(
        "ShopSight AI Starting..."
    )

    app_logger.info(
        "=" * 60
    )

    initialize()

    if health_check():

        scheduler_thread = threading.Thread(

            target=run_scheduler,

            daemon=True
        )

        scheduler_thread.start()

        time.sleep(2)

        run_api()

    else:

        app_logger.error(
            "Health Check Failed"
        )