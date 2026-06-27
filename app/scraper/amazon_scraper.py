"""
Amazon scraper for ShopSight-AI.
"""

import hashlib
from urllib.parse import urljoin

from bs4 import BeautifulSoup

from app.scraper.base_scraper import BaseScraper


class AmazonScraper(BaseScraper):
    """Scraper for Amazon search/result pages."""

    def __init__(self):
        super().__init__(
            base_url="https://www.amazon.in/"
        )

    def scrape(self):
        html = self.fetch_page(self.base_url)

        if not html:
            return []

        return self.parse_data(html)

    def parse_data(self, raw_data):
        soup = BeautifulSoup(raw_data, "html.parser")
        cards = soup.select("[data-component-type='s-search-result']")
        products = []

        for card in cards:
            title_node = card.select_one("h2 span")
            link_node = card.select_one("h2 a")
            price_node = card.select_one(".a-price .a-offscreen")
            rating_node = card.select_one(".a-icon-alt")
            review_node = card.select_one("span.a-size-base.s-underline-text")
            image_node = card.select_one("img.s-image")

            if not title_node or not price_node or not link_node:
                continue

            name = self.clean_text(
                title_node.get_text()
            )
            product_url = urljoin(
                self.base_url,
                link_node.get("href", "")
            )
            price = self.clean_price(
                price_node.get_text()
            )

            product = {
                "sku": hashlib.sha1(product_url.encode("utf-8")).hexdigest()[:16],
                "name": name,
                "brand": "Amazon",
                "category": "Marketplace",
                "current_price": price,
                "original_price": price,
                "discount_percentage": 0,
                "rating": self._parse_rating(
                    rating_node.get_text() if rating_node else ""
                ),
                "review_count": self._parse_int(
                    review_node.get_text() if review_node else ""
                ),
                "stock_status": "Available",
                "is_available": True,
                "image_url": image_node.get("src") if image_node else None,
                "product_url": product_url,
                "source_website": "Amazon",
                "description": None,
                "tags": ["amazon", "marketplace"],
            }

            if self.validate_product(product):
                products.append(product)

        self.scraped_count += len(products)
        return products

    @staticmethod
    def _parse_rating(text):
        try:
            return float(text.split()[0])
        except (IndexError, ValueError):
            return 0

    @staticmethod
    def _parse_int(text):
        digits = "".join(
            char
            for char in text
            if char.isdigit()
        )

        return int(digits or 0)
