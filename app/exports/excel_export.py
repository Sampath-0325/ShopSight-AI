"""
Advanced Excel Export Engine
ShopSight AI
"""

import os
from datetime import datetime

from openpyxl import Workbook
from openpyxl.styles import (
    Font,
    PatternFill,
    Alignment
)
from openpyxl.utils import get_column_letter


class ExcelExporter:

    def __init__(self):

        self.export_directory = (
            "data/exports"
        )

        os.makedirs(
            self.export_directory,
            exist_ok=True
        )

    # =====================================================
    # FILE NAME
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

            f"{prefix}_{timestamp}.xlsx"
        )

    # =====================================================
    # HEADER STYLE
    # =====================================================

    def style_header(
        self,
        worksheet
    ):

        header_fill = PatternFill(
            fill_type="solid",
            start_color="1F4E78"
        )

        header_font = Font(
            bold=True,
            color="FFFFFF"
        )

        for cell in worksheet[1]:

            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(
                horizontal="center"
            )

    # =====================================================
    # AUTO WIDTH
    # =====================================================

    def auto_adjust_columns(
        self,
        worksheet
    ):

        for column in worksheet.columns:

            max_length = 0

            column_letter = (
                get_column_letter(
                    column[0].column
                )
            )

            for cell in column:

                try:

                    if len(
                        str(cell.value)
                    ) > max_length:

                        max_length = len(
                            str(cell.value)
                        )

                except:
                    pass

            worksheet.column_dimensions[
                column_letter
            ].width = max_length + 3

    # =====================================================
    # PRODUCTS SHEET
    # =====================================================

    def create_products_sheet(
        self,
        workbook,
        products
    ):

        ws = workbook.create_sheet(
            "Products"
        )

        headers = [

            "ID",
            "Name",
            "Brand",
            "Category",
            "Price",
            "Original Price",
            "Discount %",
            "Rating",
            "Reviews",
            "Stock",
            "Source"
        ]

        ws.append(headers)

        self.style_header(ws)

        for product in products:

            ws.append([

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
                product.source_website
            ])

        self.auto_adjust_columns(ws)

    # =====================================================
    # ANALYTICS SHEET
    # =====================================================

    def create_analytics_sheet(
        self,
        workbook,
        analytics_data
    ):

        ws = workbook.create_sheet(
            "Analytics"
        )

        ws.append([
            "Metric",
            "Value"
        ])

        self.style_header(ws)

        for key, value in analytics_data.items():

            ws.append([
                key,
                value
            ])

        self.auto_adjust_columns(ws)

    # =====================================================
    # MARKET INSIGHTS SHEET
    # =====================================================

    def create_market_sheet(
        self,
        workbook,
        insights
    ):

        ws = workbook.create_sheet(
            "Market Insights"
        )

        ws.append([

            "Category",
            "Average Price",
            "Average Rating",
            "Products"
        ])

        self.style_header(ws)

        for item in insights:

            ws.append([

                item.get("category"),

                item.get(
                    "average_price"
                ),

                item.get(
                    "average_rating"
                ),

                item.get(
                    "total_products"
                )
            ])

        self.auto_adjust_columns(ws)

    # =====================================================
    # EXECUTIVE SUMMARY SHEET
    # =====================================================

    def create_summary_sheet(
        self,
        workbook,
        summary_data
    ):

        ws = workbook.active

        ws.title = "Executive Summary"

        ws["A1"] = "ShopSight AI Report"

        ws["A1"].font = Font(
            bold=True,
            size=18
        )

        ws.append([])

        for key, value in summary_data.items():

            ws.append([
                key,
                value
            ])

        self.auto_adjust_columns(ws)

    # =====================================================
    # COMPLETE REPORT
    # =====================================================

    def export_complete_report(

        self,

        products,

        analytics,

        market_insights,

        summary
    ):

        filename = self.generate_filename(
            "shopsight_report"
        )

        workbook = Workbook()

        self.create_summary_sheet(

            workbook,

            summary
        )

        self.create_products_sheet(

            workbook,

            products
        )

        self.create_analytics_sheet(

            workbook,

            analytics
        )

        self.create_market_sheet(

            workbook,

            market_insights
        )

        workbook.save(
            filename
        )

        return filename

    # =====================================================
    # SIMPLE PRODUCT EXPORT
    # =====================================================

    def export_products_only(
        self,
        products
    ):

        filename = self.generate_filename(
            "products"
        )

        workbook = Workbook()

        self.create_products_sheet(

            workbook,

            products
        )

        workbook.save(
            filename
        )

        return filename

    # =====================================================
    # EXPORT INFO
    # =====================================================

    def export_metadata(
        self,
        file_path
    ):

        return {

            "file":

                file_path,

            "generated_at":

                datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                ),

            "format":

                "XLSX"
        }