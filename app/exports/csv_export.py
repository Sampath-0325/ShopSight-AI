"""
Advanced CSV Export Engine
ShopSight AI
"""

import csv
import os
from datetime import datetime


class CSVExporter:

    def __init__(self):

        self.export_directory = (
            "data/exports"
        )

        os.makedirs(
            self.export_directory,
            exist_ok=True
        )

    # =====================================================
    # GENERATE FILE NAME
    # =====================================================

    def generate_filename(
        self,
        prefix
    ):

        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S"
        )

        return os.path.join(

            self.export_directory,

            f"{prefix}_{timestamp}.csv"
        )

    # =====================================================
    # EXPORT PRODUCTS
    # =====================================================

    def export_products(
        self,
        products,
        filename=None
    ):

        if filename is None:

            filename = self.generate_filename(
                "products"
            )

        with open(

            filename,

            "w",

            newline="",

            encoding="utf-8"

        ) as file:

            writer = csv.writer(file)

            writer.writerow([

                "ID",

                "Name",

                "Brand",

                "Category",

                "Current Price",

                "Original Price",

                "Discount %",

                "Rating",

                "Reviews",

                "Stock Status",

                "Source Website",

                "Product URL"
            ])

            for product in products:

                writer.writerow([

                    product.id,

                    product.name,

                    product.brand,

                    product.category,

                    product.current_price,

                    product.original_price,

                    product.discount_percentage,

                    product.rating,

                    product.review_count,

                    product.stock_status,

                    product.source_website,

                    product.product_url
                ])

        return filename

    # =====================================================
    # EXPORT PRICE HISTORY
    # =====================================================

    def export_price_history(
        self,
        history,
        filename=None
    ):

        if filename is None:

            filename = self.generate_filename(
                "price_history"
            )

        with open(

            filename,

            "w",

            newline="",

            encoding="utf-8"

        ) as file:

            writer = csv.writer(file)

            writer.writerow([

                "Product ID",

                "Old Price",

                "New Price",

                "Difference",

                "Percentage Change",

                "Detected At"
            ])

            for item in history:

                writer.writerow([

                    item.product_id,

                    item.old_price,

                    item.new_price,

                    item.price_difference,

                    item.percentage_change,

                    item.detected_at
                ])

        return filename

    # =====================================================
    # EXPORT ANALYTICS
    # =====================================================

    def export_analytics(
        self,
        analytics_data,
        filename=None
    ):

        if filename is None:

            filename = self.generate_filename(
                "analytics"
            )

        with open(

            filename,

            "w",

            newline="",

            encoding="utf-8"

        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                "Metric",
                "Value"
            ])

            for key, value in analytics_data.items():

                writer.writerow([
                    key,
                    value
                ])

        return filename

    # =====================================================
    # EXPORT MARKET INSIGHTS
    # =====================================================

    def export_market_insights(
        self,
        insights,
        filename=None
    ):

        if filename is None:

            filename = self.generate_filename(
                "market_insights"
            )

        with open(

            filename,

            "w",

            newline="",

            encoding="utf-8"

        ) as file:

            writer = csv.writer(file)

            writer.writerow([

                "Category",

                "Average Price",

                "Average Rating",

                "Products"
            ])

            for item in insights:

                writer.writerow([

                    item.get("category"),

                    item.get("average_price"),

                    item.get("average_rating"),

                    item.get("total_products")
                ])

        return filename

    # =====================================================
    # EXPORT CUSTOM DATASET
    # =====================================================

    def export_custom_dataset(
        self,
        data,
        columns,
        filename=None
    ):

        if filename is None:

            filename = self.generate_filename(
                "custom_export"
            )

        with open(

            filename,

            "w",

            newline="",

            encoding="utf-8"

        ) as file:

            writer = csv.DictWriter(

                file,

                fieldnames=columns
            )

            writer.writeheader()

            for row in data:

                writer.writerow(row)

        return filename

    # =====================================================
    # EXPORT DASHBOARD REPORT
    # =====================================================

    def export_dashboard_summary(
        self,
        dashboard_metrics,
        filename=None
    ):

        if filename is None:

            filename = self.generate_filename(
                "dashboard_summary"
            )

        with open(

            filename,

            "w",

            newline="",

            encoding="utf-8"

        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                "Metric",
                "Value"
            ])

            for key, value in dashboard_metrics.items():

                writer.writerow([
                    key,
                    value
                ])

        return filename

    # =====================================================
    # EXPORT METADATA
    # =====================================================

    def export_metadata(
        self,
        filename
    ):

        return {

            "file_path": filename,

            "generated_at":
                datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                ),

            "format":
                "CSV"
        }