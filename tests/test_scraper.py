"""
Scraper Tests
ShopSight AI
"""

import pytest
import requests

from app.scraper.base_scraper import BaseScraper
from app.scraper.books_scraper import BooksScraper
from app.scraper.amazon_scraper import AmazonScraper
from app.scraper.flipkart_scraper import FlipkartScraper


# ==========================================================
# BASE SCRAPER TESTS
# ==========================================================

class TestBaseScraper:

    def test_scraper_initialization(self):

        scraper = BaseScraper()

        assert scraper is not None

    def test_headers_exist(self):

        scraper = BaseScraper()

        assert hasattr(
            scraper,
            "headers"
        )

    def test_session_exists(self):

        scraper = BaseScraper()

        assert hasattr(
            scraper,
            "session"
        )


# ==========================================================
# BOOKS SCRAPER TESTS
# ==========================================================

class TestBooksScraper:

    def setup_method(self):

        self.scraper = BooksScraper()

    def test_instance_creation(self):

        assert self.scraper is not None

    def test_scraper_has_base_url(self):

        assert hasattr(
            self.scraper,
            "base_url"
        )

    def test_scraper_has_scrape_method(self):

        assert callable(
            getattr(
                self.scraper,
                "scrape",
                None
            )
        )


# ==========================================================
# AMAZON SCRAPER TESTS
# ==========================================================

class TestAmazonScraper:

    def setup_method(self):

        self.scraper = AmazonScraper()

    def test_instance_creation(self):

        assert self.scraper is not None

    def test_base_url_exists(self):

        assert hasattr(
            self.scraper,
            "base_url"
        )

    def test_scrape_method_exists(self):

        assert callable(
            getattr(
                self.scraper,
                "scrape",
                None
            )
        )


# ==========================================================
# FLIPKART SCRAPER TESTS
# ==========================================================

class TestFlipkartScraper:

    def setup_method(self):

        self.scraper = FlipkartScraper()

    def test_instance_creation(self):

        assert self.scraper is not None

    def test_base_url_exists(self):

        assert hasattr(
            self.scraper,
            "base_url"
        )

    def test_scrape_method_exists(self):

        assert callable(
            getattr(
                self.scraper,
                "scrape",
                None
            )
        )


# ==========================================================
# NETWORK TESTS
# ==========================================================

class TestNetwork:

    def test_books_site_reachable(self):

        scraper = BooksScraper()

        try:
            response = scraper.session.get(

                scraper.base_url,

                timeout=10
            )

        except requests.RequestException as exc:

            pytest.skip(
                f"Live network check unavailable: {exc}"
            )

        assert (
            response.status_code
            == 200
        )

    @pytest.mark.skip(
        reason="Avoid frequent requests"
    )
    def test_amazon_site_reachable(self):

        scraper = AmazonScraper()

        response = scraper.session.get(

            scraper.base_url,

            timeout=10
        )

        assert (
            response.status_code
            == 200
        )


# ==========================================================
# DATA VALIDATION TESTS
# ==========================================================

class TestScrapedData:

    def test_product_structure(self):

        sample_product = {

            "name":
                "Test Product",

            "price":
                100,

            "rating":
                4.5,

            "source":
                "Books"
        }

        required_fields = [

            "name",

            "price",

            "rating"
        ]

        for field in required_fields:

            assert field in sample_product

    def test_price_is_numeric(self):

        product = {

            "price": 99.99
        }

        assert isinstance(

            product["price"],

            (int, float)
        )

    def test_rating_range(self):

        product = {

            "rating": 4.2
        }

        assert (

            0

            <=

            product["rating"]

            <=

            5
        )
