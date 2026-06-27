"""
Base Scraper Framework
ShopSight AI
"""

import random
import re
import time
import requests

from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


class BaseScraper:

    USER_AGENTS = [

        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/125.0.0.0 Safari/537.36",

        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/124.0 Safari/537.36",

        "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/123.0 Safari/537.36"
    ]

    def __init__(
        self,
        base_url=None,
        timeout=15,
        retries=3
    ):

        self.base_url = base_url or ""

        self.timeout = timeout

        self.retries = retries

        self.scraped_count = 0

        self.failed_count = 0

        self.headers = self.get_headers()

        self.session = self._create_session()

    # ======================================================
    # SESSION CREATION
    # ======================================================

    def _create_session(self):

        session = requests.Session()

        retry_strategy = Retry(

            total=self.retries,

            backoff_factor=1,

            status_forcelist=[
                429,
                500,
                502,
                503,
                504
            ]
        )

        adapter = HTTPAdapter(
            max_retries=retry_strategy
        )

        session.mount(
            "http://",
            adapter
        )

        session.mount(
            "https://",
            adapter
        )

        return session

    # ======================================================
    # HEADERS
    # ======================================================

    def get_headers(self):

        return {

            "User-Agent": random.choice(
                self.USER_AGENTS
            ),

            "Accept":
                "text/html,"
                "application/xhtml+xml,"
                "application/xml",

            "Connection":
                "keep-alive"
        }

    # ======================================================
    # FETCH PAGE
    # ======================================================

    def fetch_page(
        self,
        url
    ):

        try:

            response = self.session.get(

                url,

                headers=self.get_headers(),

                timeout=self.timeout
            )

            response.raise_for_status()

            return response.text

        except Exception as e:

            self.failed_count += 1

            print(
                f"[ERROR] {url} : {e}"
            )

            return None

    # ======================================================
    # SAFE DELAY
    # ======================================================

    def random_delay(

        self,

        min_seconds=1,

        max_seconds=3
    ):

        time.sleep(

            random.uniform(

                min_seconds,

                max_seconds
            )
        )

    # ======================================================
    # DATA VALIDATION
    # ======================================================

    def validate_product(
        self,
        product
    ):

        required_fields = [

            "name",

            "current_price",

            "product_url"
        ]

        for field in required_fields:

            if field not in product:

                return False

            if product[field] is None:

                return False

        return True

    # ======================================================
    # CLEAN TEXT
    # ======================================================

    @staticmethod
    def clean_text(text):

        if not text:
            return ""

        return " ".join(
            text.strip().split()
        )

    # ======================================================
    # CLEAN PRICE
    # ======================================================

    @staticmethod
    def clean_price(price_text):

        try:

            cleaned = re.sub(
                r"[^\d.]",
                "",
                str(price_text)
            )

            return float(cleaned)

            cleaned = (

                price_text

                .replace("₹", "")

                .replace("$", "")

                .replace("£", "")

                .replace(",", "")

                .strip()
            )

            return float(cleaned)

        except (TypeError, ValueError):

            return 0.0

    # ======================================================
    # SCRAPE STATS
    # ======================================================

    def get_statistics(self):

        return {

            "scraped":

                self.scraped_count,

            "failed":

                self.failed_count,

            "success_rate":

                round(

                    (
                        self.scraped_count
                        /
                        max(
                            self.scraped_count
                            +
                            self.failed_count,
                            1
                        )
                    )
                    * 100,

                    2
                )
        }

    # ======================================================
    # ABSTRACT METHOD STUBS
    # ======================================================

    def scrape(self):
        """
        Main scraping function.
        """
        raise NotImplementedError(
            "Subclasses must implement the scrape() method."
        )

    def parse_data(
        self,
        html
    ):
        """
        Parse HTML content.
        """
        raise NotImplementedError(
            "Subclasses must implement the parse_data() method."
        )
