"""
Flipkart scraper for ShopSight-AI.
"""

import hashlib
from urllib.parse import urljoin

from bs4 import BeautifulSoup

from app.scraper.base_scraper import BaseScraper


class FlipkartScraper(BaseScraper):
    """Scraper for Flipkart result pages."""

    def __init__(self):
        super().__init__(
            base_url="https://www.flipkart.com/"
        )

    def scrape(self):
        html = self.fetch_page(self.base_url)

        if not html:
            return []

        return self.parse_data(html)

    def parse_data(self, raw_data):
        soup = BeautifulSoup(raw_data, "html.parser")
        cards = soup.select("div[data-id], div._1AtVbE")
        products = []

        for card in cards:
            title_node = (
                card.select_one("div._4rR01T")
                or card.select_one("div.KzDlHZ")
                or card.select_one("a.s1Q9rs")
                or card.select_one("a.IRpwTa")
            )
            link_node = card.select_one("a[href]")
            price_node = (
                card.select_one("div._30jeq3")
                or card.select_one("div.Nx9bqj")
            )
            original_price_node = (
                card.select_one("div._3I9_wc")
                or card.select_one("div.yRaY8j")
            )
            rating_node = card.select_one("div._3LWZlK, div.XQDdHH")
            image_node = card.select_one("img")

            if not title_node or not price_node or not link_node:
                continue

            name = self.clean_text(
                title_node.get_text()
            )
            product_url = urljoin(
                self.base_url,
                link_node.get("href", "")
            )
            current_price = self.clean_price(
                price_node.get_text()
            )
            original_price = (
                self.clean_price(original_price_node.get_text())
                if original_price_node
                else current_price
            )
            discount = 0

            if original_price:
                discount = round(
                    ((original_price - current_price) / original_price) * 100,
                    2
                )

            product = {
                "sku": card.get("data-id") or hashlib.sha1(product_url.encode("utf-8")).hexdigest()[:16],
                "name": name,
                "brand": "Flipkart",
                "category": "Marketplace",
                "current_price": current_price,
                "original_price": original_price,
                "discount_percentage": max(discount, 0),
                "rating": self._parse_rating(
                    rating_node.get_text() if rating_node else ""
                ),
                "review_count": 0,
                "stock_status": "Available",
                "is_available": True,
                "image_url": image_node.get("src") if image_node else None,
                "product_url": product_url,
                "source_website": "Flipkart",
                "description": None,
                "tags": ["flipkart", "marketplace"],
            }

            if self.validate_product(product):
                products.append(product)

        self.scraped_count += len(products)
        return products

    @staticmethod
    def _parse_rating(text):
        try:
            return float(text.strip().split()[0])
        except (IndexError, ValueError):
            return 0
