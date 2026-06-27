"""
BooksToScrape Scraper
ShopSight AI
"""

from bs4 import BeautifulSoup
from urllib.parse import urljoin

from app.scraper.base_scraper import BaseScraper
from app.database.db import db_session
from app.database.crud import bulk_insert_products


class BooksScraper(BaseScraper):

    def __init__(self):

        super().__init__(
            base_url="https://books.toscrape.com/"
        )

    # =====================================================
    # MAIN SCRAPER
    # =====================================================

    def scrape(self):

        all_products = []

        print(
            "\nStarting BooksToScrape Scraping...\n"
        )

        for page in range(1, 51):

            if page == 1:

                page_url = self.base_url

            else:

                page_url = (
                    f"{self.base_url}"
                    f"catalogue/page-{page}.html"
                )

            print(
                f"Scraping Page {page}"
            )

            html = self.fetch_page(
                page_url
            )

            if not html:

                continue

            products = self.parse_data(
                html
            )

            all_products.extend(
                products
            )

            self.scraped_count += len(
                products
            )

            self.random_delay(
                0.5,
                1.5
            )

        print(
            f"\nTotal Products Found: "
            f"{len(all_products)}"
        )

        self.save_products(
            all_products
        )

        return all_products

    # =====================================================
    # PARSE HTML
    # =====================================================

    def parse_data(
        self,
        html
    ):

        soup = BeautifulSoup(
            html,
            "html.parser"
        )

        books = soup.find_all(
            "article",
            class_="product_pod"
        )

        products = []

        for book in books:

            try:

                title = (
                    book
                    .find("h3")
                    .find("a")
                    .get("title")
                )

                relative_url = (
                    book
                    .find("h3")
                    .find("a")
                    .get("href")
                )

                product_url = urljoin(
                    self.base_url,
                    relative_url
                )

                image_relative = (
                    book
                    .find("img")
                    .get("src")
                )

                image_url = urljoin(
                    self.base_url,
                    image_relative
                )

                price_raw = (
                    book
                    .find(
                        "p",
                        class_="price_color"
                    )
                    .text
                )
                import re
                price_text = re.sub(r'[^\d.]', '', price_raw)

                rating_class = (
                    book
                    .find(
                        "p",
                        class_="star-rating"
                    )
                    .get("class")
                )

                rating = (
                    self.convert_rating(
                        rating_class
                    )
                )

                url_parts = product_url.rstrip('/').split('/')
                sku = url_parts[-2] if url_parts[-1] == 'index.html' else url_parts[-1]
                
                product = {

                    "sku":
                        sku,

                    "name":
                        self.clean_text(title),

                    "brand":
                        "Unknown",

                    "category":
                        "Books",

                    "current_price":
                        float(price_text),

                    "original_price":
                        float(price_text),

                    "discount_percentage":
                        0,

                    "rating":
                        rating,

                    "review_count":
                        0,

                    "stock_status":
                        "In Stock",

                    "is_available":
                        True,

                    "image_url":
                        image_url,

                    "product_url":
                        product_url,

                    "source_website":
                        "BooksToScrape",

                    "description":
                        None,

                    "tags":
                        ["books"]
                }

                if self.validate_product(
                    product
                ):

                    products.append(
                        product
                    )

            except Exception as e:

                print(
                    f"Error Parsing Product:"
                    f" {e}"
                )

                continue

        return products

    # =====================================================
    # RATING CONVERTER
    # =====================================================

    def convert_rating(
        self,
        rating_class
    ):

        mapping = {

            "One": 1,

            "Two": 2,

            "Three": 3,

            "Four": 4,

            "Five": 5
        }

        for item in rating_class:

            if item in mapping:

                return mapping[item]

        return 0

    # =====================================================
    # SAVE PRODUCTS
    # =====================================================

    def save_products(
        self,
        products
    ):

        if not products:

            print(
                "No products found."
            )

            return

        with db_session() as db:

            result = (
                bulk_insert_products(
                    db,
                    products
                )
            )

        print("\nDatabase Update")

        print(
            f"Inserted: "
            f"{result['inserted']}"
        )

        print(
            f"Updated: "
            f"{result['updated']}"
        )

    # =====================================================
    # SCRAPER SUMMARY
    # =====================================================

    def summary(self):

        stats = (
            self.get_statistics()
        )

        print("\nScraper Statistics")

        print(
            f"Products Scraped : "
            f"{stats['scraped']}"
        )

        print(
            f"Failed Requests : "
            f"{stats['failed']}"
        )

        print(
            f"Success Rate : "
            f"{stats['success_rate']}%"
        )


# =========================================================
# STANDALONE TEST
# =========================================================

if __name__ == "__main__":

    scraper = BooksScraper()

    scraper.scrape()

    scraper.summary()