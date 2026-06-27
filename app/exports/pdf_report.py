"""
Enterprise PDF Reporting Engine
ShopSight AI
"""

import os
from datetime import datetime

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    PageBreak,
    Table,
    TableStyle
)


class PDFReporter:

    def __init__(self):

        self.export_directory = (
            "data/exports"
        )

        os.makedirs(
            self.export_directory,
            exist_ok=True
        )

        self.styles = (
            getSampleStyleSheet()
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

            f"{prefix}_{timestamp}.pdf"
        )

    # =====================================================
    # TABLE STYLE
    # =====================================================

    def get_table_style(self):

        return TableStyle([

            (
                "BACKGROUND",
                (0, 0),
                (-1, 0),
                colors.darkblue
            ),

            (
                "TEXTCOLOR",
                (0, 0),
                (-1, 0),
                colors.white
            ),

            (
                "FONTNAME",
                (0, 0),
                (-1, 0),
                "Helvetica-Bold"
            ),

            (
                "GRID",
                (0, 0),
                (-1, -1),
                1,
                colors.black
            ),

            (
                "BACKGROUND",
                (0, 1),
                (-1, -1),
                colors.whitesmoke
            )
        ])

    # =====================================================
    # COVER PAGE
    # =====================================================

    def build_cover_page(
        self,
        elements
    ):

        title = Paragraph(

            "ShopSight AI",

            self.styles["Title"]
        )

        subtitle = Paragraph(

            "Product Intelligence & Market Analytics Report",

            self.styles["Heading2"]
        )

        date = Paragraph(

            f"Generated On: "
            f"{datetime.now().strftime('%d %B %Y %H:%M')}",

            self.styles["Normal"]
        )

        elements.append(title)

        elements.append(
            Spacer(1, 30)
        )

        elements.append(subtitle)

        elements.append(
            Spacer(1, 20)
        )

        elements.append(date)

        elements.append(
            PageBreak()
        )

    # =====================================================
    # EXECUTIVE SUMMARY
    # =====================================================

    def executive_summary(
        self,
        elements,
        summary_data
    ):

        elements.append(

            Paragraph(

                "Executive Summary",

                self.styles["Heading1"]
            )
        )

        elements.append(
            Spacer(1, 10)
        )

        data = [

            ["Metric", "Value"]
        ]

        for key, value in summary_data.items():

            data.append([

                str(key),

                str(value)
            ])

        table = Table(data)

        table.setStyle(
            self.get_table_style()
        )

        elements.append(table)

        elements.append(
            Spacer(1, 20)
        )

    # =====================================================
    # ANALYTICS SECTION
    # =====================================================

    def analytics_section(
        self,
        elements,
        analytics
    ):

        elements.append(

            Paragraph(

                "Analytics Overview",

                self.styles["Heading1"]
            )
        )

        elements.append(
            Spacer(1, 10)
        )

        data = [

            ["Metric", "Value"]
        ]

        for key, value in analytics.items():

            data.append([

                str(key),

                str(value)
            ])

        table = Table(data)

        table.setStyle(
            self.get_table_style()
        )

        elements.append(table)

        elements.append(
            Spacer(1, 20)
        )

    # =====================================================
    # MARKET INSIGHTS
    # =====================================================

    def market_insights_section(
        self,
        elements,
        insights
    ):

        elements.append(

            Paragraph(

                "Market Insights",

                self.styles["Heading1"]
            )
        )

        elements.append(
            Spacer(1, 10)
        )

        data = [[

            "Category",

            "Avg Price",

            "Avg Rating",

            "Products"
        ]]

        for item in insights:

            data.append([

                item.get("category"),

                item.get("average_price"),

                item.get("average_rating"),

                item.get("total_products")
            ])

        table = Table(data)

        table.setStyle(
            self.get_table_style()
        )

        elements.append(table)

        elements.append(
            Spacer(1, 20)
        )

    # =====================================================
    # TOP PRODUCTS
    # =====================================================

    def top_products_section(
        self,
        elements,
        products
    ):

        elements.append(

            Paragraph(

                "Top Products",

                self.styles["Heading1"]
            )
        )

        elements.append(
            Spacer(1, 10)
        )

        data = [[

            "Name",

            "Price",

            "Rating",

            "Discount %"
        ]]

        for product in products[:20]:

            data.append([

                product.name,

                product.current_price,

                product.rating,

                product.discount_percentage
            ])

        table = Table(data)

        table.setStyle(
            self.get_table_style()
        )

        elements.append(table)

    # =====================================================
    # COMPLETE REPORT
    # =====================================================

    def generate_complete_report(

        self,

        summary,

        analytics,

        insights,

        products
    ):

        filename = self.generate_filename(
            "shopsight_report"
        )

        doc = SimpleDocTemplate(

            filename,

            pagesize=A4
        )

        elements = []

        self.build_cover_page(
            elements
        )

        self.executive_summary(

            elements,

            summary
        )

        self.analytics_section(

            elements,

            analytics
        )

        self.market_insights_section(

            elements,

            insights
        )

        self.top_products_section(

            elements,

            products
        )

        doc.build(elements)

        return filename

    # =====================================================
    # SIMPLE PRODUCT REPORT
    # =====================================================

    def generate_product_report(
        self,
        products
    ):

        filename = self.generate_filename(
            "products_report"
        )

        doc = SimpleDocTemplate(
            filename,
            pagesize=A4
        )

        elements = []

        elements.append(

            Paragraph(

                "Products Report",

                self.styles["Title"]
            )
        )

        elements.append(
            Spacer(1, 20)
        )

        data = [[

            "Name",

            "Price",

            "Rating"
        ]]

        for product in products:

            data.append([

                product.name,

                product.current_price,

                product.rating
            ])

        table = Table(data)

        table.setStyle(
            self.get_table_style()
        )

        elements.append(table)

        doc.build(elements)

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
                "PDF"
        }