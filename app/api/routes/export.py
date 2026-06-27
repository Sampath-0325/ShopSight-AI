"""
Export API Routes
ShopSight AI
"""

from fastapi import APIRouter
from fastapi import Depends
from fastapi.responses import FileResponse

from sqlalchemy.orm import Session

from app.database.db import get_db
from app.database.models import Product

from app.analytics.market_insights import (
    MarketInsights
)

from app.analytics.price_tracker import (
    PriceTracker
)

from app.exports.csv_export import (
    CSVExporter
)

from app.exports.excel_export import (
    ExcelExporter
)

from app.exports.pdf_report import (
    PDFReporter
)

router = APIRouter()

csv_exporter = CSVExporter()
excel_exporter = ExcelExporter()
pdf_reporter = PDFReporter()

market_insights = MarketInsights()
price_tracker = PriceTracker()


# ==========================================================
# CSV PRODUCT EXPORT
# ==========================================================

@router.get("/csv/products")
async def export_products_csv(
    db: Session = Depends(get_db)
):

    products = (
        db.query(Product)
        .all()
    )

    file_path = (
        csv_exporter.export_products(
            products
        )
    )

    return FileResponse(

        path=file_path,

        filename=file_path.split("/")[-1],

        media_type="text/csv"
    )


# ==========================================================
# CSV ANALYTICS EXPORT
# ==========================================================

@router.get("/csv/analytics")
async def export_analytics_csv(
    db: Session = Depends(get_db)
):

    analytics = (
        price_tracker.market_price_summary(
            db
        )
    )

    file_path = (
        csv_exporter.export_analytics(
            analytics
        )
    )

    return FileResponse(

        path=file_path,

        filename=file_path.split("/")[-1],

        media_type="text/csv"
    )


# ==========================================================
# EXCEL PRODUCTS EXPORT
# ==========================================================

@router.get("/excel/products")
async def export_products_excel(
    db: Session = Depends(get_db)
):

    products = (
        db.query(Product)
        .all()
    )

    file_path = (
        excel_exporter.export_products_only(
            products
        )
    )

    return FileResponse(

        path=file_path,

        filename=file_path.split("/")[-1],

        media_type=(
            "application/"
            "vnd.openxmlformats-"
            "officedocument."
            "spreadsheetml.sheet"
        )
    )


# ==========================================================
# EXECUTIVE EXCEL REPORT
# ==========================================================

@router.get("/excel/executive-report")
async def executive_excel_report(
    db: Session = Depends(get_db)
):

    products = (
        db.query(Product)
        .all()
    )

    analytics = (
        price_tracker.market_price_summary(
            db
        )
    )

    insights = (
        market_insights.category_price_analysis(
            db
        )
    )

    summary = (
        market_insights.executive_kpis(
            db
        )
    )

    file_path = (

        excel_exporter
        .export_complete_report(

            products,

            analytics,

            insights,

            summary
        )
    )

    return FileResponse(

        path=file_path,

        filename=file_path.split("/")[-1],

        media_type=(
            "application/"
            "vnd.openxmlformats-"
            "officedocument."
            "spreadsheetml.sheet"
        )
    )


# ==========================================================
# PDF EXECUTIVE REPORT
# ==========================================================

@router.get("/pdf/executive-report")
async def executive_pdf_report(
    db: Session = Depends(get_db)
):

    products = (
        db.query(Product)
        .all()
    )

    analytics = (
        price_tracker.market_price_summary(
            db
        )
    )

    insights = (
        market_insights.category_price_analysis(
            db
        )
    )

    summary = (
        market_insights.executive_kpis(
            db
        )
    )

    file_path = (

        pdf_reporter
        .generate_complete_report(

            summary,

            analytics,

            insights,

            products
        )
    )

    return FileResponse(

        path=file_path,

        filename=file_path.split("/")[-1],

        media_type="application/pdf"
    )


# ==========================================================
# PDF PRODUCTS REPORT
# ==========================================================

@router.get("/pdf/products")
async def products_pdf_report(
    db: Session = Depends(get_db)
):

    products = (
        db.query(Product)
        .all()
    )

    file_path = (
        pdf_reporter
        .generate_product_report(
            products
        )
    )

    return FileResponse(

        path=file_path,

        filename=file_path.split("/")[-1],

        media_type="application/pdf"
    )


# ==========================================================
# EXPORT STATUS
# ==========================================================

@router.get("/status")
async def export_status():

    return {

        "csv_export":
            True,

        "excel_export":
            True,

        "pdf_export":
            True,

        "supported_formats": [

            "CSV",

            "XLSX",

            "PDF"
        ]
    }