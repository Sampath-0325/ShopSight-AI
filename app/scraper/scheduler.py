"""
Enterprise Scraper Scheduler
ShopSight AI
"""

import time
import traceback
from datetime import datetime

from apscheduler.schedulers.background import (
    BackgroundScheduler
)

from apscheduler.executors.pool import (
    ThreadPoolExecutor
)

from apscheduler.jobstores.memory import (
    MemoryJobStore
)

from app.scraper.books_scraper import (
    BooksScraper
)

from app.database.db import (
    db_session
)

from app.database.models import (
    ScrapeLog
)


class ScraperScheduler:

    def __init__(self):

        jobstores = {

            "default": MemoryJobStore()
        }

        executors = {

            "default": ThreadPoolExecutor(
                max_workers=10
            )
        }

        self.scheduler = (
            BackgroundScheduler(

                jobstores=jobstores,

                executors=executors,

                timezone="Asia/Kolkata"
            )
        )

    # ==================================================
    # BOOK SCRAPER JOB
    # ==================================================

    def run_books_scraper(self):

        start_time = time.time()

        products_found = 0

        success = False

        error_message = None

        try:

            print(
                f"\n[{datetime.now()}]"
                " Starting Books Scraper"
            )

            scraper = BooksScraper()

            products = scraper.scrape()

            products_found = len(products)

            success = True

            print(
                f"Completed."
                f" Products: {products_found}"
            )

        except Exception as e:

            error_message = str(e)

            traceback.print_exc()

        execution_time = (
            round(
                time.time() - start_time,
                2
            )
        )

        self.save_log(

            source="BooksToScrape",

            products_found=products_found,

            products_inserted=products_found,

            products_updated=0,

            execution_time=execution_time,

            success=success,

            error_message=error_message
        )

    # ==================================================
    # SAVE SCRAPE LOG
    # ==================================================

    def save_log(
        self,
        source,
        products_found,
        products_inserted,
        products_updated,
        execution_time,
        success,
        error_message
    ):

        try:

            with db_session() as db:

                log = ScrapeLog(

                    source=source,

                    products_found=products_found,

                    products_inserted=products_inserted,

                    products_updated=products_updated,

                    execution_time=execution_time,

                    success=success,

                    error_message=error_message
                )

                db.add(log)

        except Exception as e:

            print(
                f"Log Save Failed: {e}"
            )

    # ==================================================
    # HOURLY JOB
    # ==================================================

    def schedule_hourly_scraping(self):

        self.scheduler.add_job(

            func=self.run_books_scraper,

            trigger="interval",

            hours=1,

            id="books_hourly",

            replace_existing=True,

            max_instances=1
        )

        print(
            "Hourly Scraper Registered"
        )

    # ==================================================
    # DAILY JOB
    # ==================================================

    def schedule_daily_scraping(self):

        self.scheduler.add_job(

            func=self.run_books_scraper,

            trigger="cron",

            hour=2,

            minute=0,

            id="books_daily",

            replace_existing=True,

            max_instances=1
        )

        print(
            "Daily Scraper Registered"
        )

    # ==================================================
    # WEEKLY JOB
    # ==================================================

    def schedule_weekly_scraping(self):

        self.scheduler.add_job(

            func=self.run_books_scraper,

            trigger="cron",

            day_of_week="sun",

            hour=1,

            minute=0,

            id="books_weekly",

            replace_existing=True,

            max_instances=1
        )

        print(
            "Weekly Scraper Registered"
        )

    # ==================================================
    # START
    # ==================================================

    def start(self):

        self.scheduler.start()

        print(
            "\nScheduler Started"
        )

        print(
            f"Jobs Loaded:"
            f" {len(self.scheduler.get_jobs())}"
        )

    # ==================================================
    # STOP
    # ==================================================

    def stop(self):

        self.scheduler.shutdown()

        print(
            "Scheduler Stopped"
        )

    # ==================================================
    # SHOW JOBS
    # ==================================================

    def list_jobs(self):

        jobs = self.scheduler.get_jobs()

        for job in jobs:

            print(
                f"{job.id}"
                f" -> "
                f"{job.next_run_time}"
            )

    # ==================================================
    # MANUAL RUN
    # ==================================================

    def run_now(self):

        self.run_books_scraper()


# ==========================================================
# START SCHEDULER HELPER
# ==========================================================

def start_scheduler():
    scheduler = ScraperScheduler()
    scheduler.schedule_hourly_scraping()
    scheduler.schedule_daily_scraping()
    scheduler.schedule_weekly_scraping()
    scheduler.start()

# ==========================================================
# TEST MODE
# ==========================================================

if __name__ == "__main__":

    scheduler = ScraperScheduler()

    scheduler.schedule_hourly_scraping()

    scheduler.start()

    scheduler.list_jobs()

    try:

        while True:

            time.sleep(60)

    except KeyboardInterrupt:

        scheduler.stop()