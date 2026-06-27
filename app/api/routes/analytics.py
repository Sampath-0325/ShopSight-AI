"""
Analytics API Routes
ShopSight AI
"""

from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.database.db import get_db

from app.analytics.price_tracker import (
    PriceTracker
)

from app.analytics.discount_engine import (
    DiscountEngine
)

from app.analytics.rating_analysis import (
    RatingAnalyzer
)

from app.analytics.market_insights import (
    MarketInsights
)
from app.api.routes.products import serialize_product

router = APIRouter()

price_tracker = PriceTracker()
discount_engine = DiscountEngine()
rating_analyzer = RatingAnalyzer()
market_insights = MarketInsights()


# ==========================================================
# MARKET SUMMARY
# ==========================================================

@router.get("/market-summary")
async def market_summary(
    db: Session = Depends(get_db)
):

    return market_insights.market_summary(
        db
    )


# ==========================================================
# EXECUTIVE KPIs
# ==========================================================

@router.get("/executive-kpis")
async def executive_kpis(
    db: Session = Depends(get_db)
):

    return market_insights.executive_kpis(
        db
    )


# ==========================================================
# MARKET HEALTH INDEX
# ==========================================================

@router.get("/market-health")
async def market_health(
    db: Session = Depends(get_db)
):

    return {

        "market_health_index":

            market_insights.market_health_index(
                db
            )
    }


# ==========================================================
# PRICE SUMMARY
# ==========================================================

@router.get("/price-summary")
async def price_summary(
    db: Session = Depends(get_db)
):

    return price_tracker.market_price_summary(
        db
    )


# ==========================================================
# PRICE HISTORY
# ==========================================================

@router.get("/price-history/{product_id}")
async def price_history(
    product_id: int,
    db: Session = Depends(get_db)
):

    history = (

        price_tracker.get_price_history(
            db,
            product_id
        )
    )

    return {
        "product_id": product_id,
        "records": [
            {
                "id": item.id,
                "product_id": item.product_id,
                "old_price": item.old_price,
                "new_price": item.new_price,
                "price_difference": item.price_difference,
                "percentage_change": item.percentage_change,
                "detected_at": item.detected_at,
            }
            for item in history
        ],
    }


# ==========================================================
# PRICE TREND CHART
# ==========================================================

@router.get("/price-trend/{product_id}")
async def trend_chart(
    product_id: int,
    db: Session = Depends(get_db)
):

    return (

        price_tracker.trend_chart_data(
            db,
            product_id
        )
    )


# ==========================================================
# TOP PRICE DROPS
# ==========================================================

@router.get("/top-price-drops")
async def top_price_drops(
    limit: int = 10,
    db: Session = Depends(get_db)
):

    drops = price_tracker.top_price_drops(
        db,
        limit
    )

    if not drops:
        products = discount_engine.top_discounted_products(
            db,
            limit
        )

        return [
            {
                "id": product.id,
                "history_id": None,
                "name": product.name,
                "title": product.name,
                "brand": product.brand,
                "category": product.category,
                "current_price": product.current_price,
                "original_price": product.original_price,
                "price_difference": (
                    (product.current_price or 0)
                    -
                    (product.original_price or product.current_price or 0)
                ),
                "percentage_change": -abs(product.discount_percentage or 0),
                "detected_at": product.last_scraped,
            }
            for product in products
            if (product.discount_percentage or 0) > 0
        ]

    return [
        {
            "id": item.product_id,
            "history_id": item.id,
            "name": item.product.name if item.product else None,
            "title": item.product.name if item.product else None,
            "brand": item.product.brand if item.product else None,
            "category": item.product.category if item.product else None,
            "current_price": item.new_price,
            "original_price": item.old_price,
            "price_difference": item.price_difference,
            "percentage_change": item.percentage_change,
            "detected_at": item.detected_at,
        }
        for item in drops
    ]


# ==========================================================
# DEAL OF THE DAY
# ==========================================================

@router.get("/deal-of-the-day")
async def deal_of_the_day(
    db: Session = Depends(get_db)
):

    deal = discount_engine.deal_of_the_day(
        db
    )

    if not deal:
        return None

    return {
        "product": serialize_product(deal["product"]),
        "deal_score": deal["deal_score"],
    }


# ==========================================================
# BEST DEALS
# ==========================================================

@router.get("/best-deals")
async def best_deals(
    limit: int = 20,
    db: Session = Depends(get_db)
):

    return [
        {
            "product": serialize_product(item["product"]),
            "deal_score": item["deal_score"],
        }
        for item in discount_engine.get_best_deals(
            db,
            limit
        )
    ]


# ==========================================================
# FLASH SALES
# ==========================================================

@router.get("/flash-sales")
async def flash_sales(
    threshold: float = 50,
    db: Session = Depends(get_db)
):

    return [
        serialize_product(product)
        for product in discount_engine.detect_flash_sales(
            db,
            threshold
        )
    ]


# ==========================================================
# DISCOUNT ANALYSIS
# ==========================================================

@router.get("/discount-analysis")
async def discount_analysis(
    db: Session = Depends(get_db)
):

    return (

        discount_engine.category_discount_analysis(
            db
        )
    )


# ==========================================================
# DISCOUNT DISTRIBUTION
# ==========================================================

@router.get("/discount-distribution")
async def discount_distribution(
    db: Session = Depends(get_db)
):

    return (

        discount_engine.discount_distribution(
            db
        )
    )


# ==========================================================
# TOP RATED PRODUCTS
# ==========================================================

@router.get("/top-rated")
async def top_rated(
    limit: int = 10,
    db: Session = Depends(get_db)
):

    return [
        serialize_product(product)
        for product in rating_analyzer.top_rated_products(
            db,
            limit
        )
    ]


# ==========================================================
# QUALITY PRODUCTS
# ==========================================================

@router.get("/quality-products")
async def quality_products(
    limit: int = 20,
    db: Session = Depends(get_db)
):

    return [
        {
            "product": serialize_product(item["product"]),
            "quality_score": item["quality_score"],
        }
        for item in rating_analyzer.best_quality_products(
            db,
            limit
        )
    ]


# ==========================================================
# CATEGORY RATINGS
# ==========================================================

@router.get("/category-ratings")
async def category_ratings(
    db: Session = Depends(get_db)
):

    return (

        rating_analyzer.category_rating_analysis(
            db
        )
    )


# ==========================================================
# RATING DISTRIBUTION
# ==========================================================

@router.get("/rating-distribution")
async def rating_distribution(
    db: Session = Depends(get_db)
):

    return (

        rating_analyzer.rating_distribution(
            db
        )
    )


# ==========================================================
# MARKET OPPORTUNITIES
# ==========================================================

@router.get("/market-opportunities")
async def opportunities(
    db: Session = Depends(get_db)
):

    return (

        market_insights.market_opportunities(
            db
        )
    )


# ==========================================================
# CATEGORY LEADERS
# ==========================================================

@router.get("/category-leaders")
async def category_leaders(
    db: Session = Depends(get_db)
):

    return (

        market_insights.category_leaders(
            db
        )
    )


# ==========================================================
# PRICE SEGMENTS
# ==========================================================

@router.get("/price-segments")
async def price_segments(
    db: Session = Depends(get_db)
):

    return (

        market_insights.price_segmentation(
            db
        )
    )


# ==========================================================
# TOP BRANDS
# ==========================================================

@router.get("/top-brands")
async def top_brands(
    limit: int = 10,
    db: Session = Depends(get_db)
):

    return (

        market_insights.top_brands(
            db,
            limit
        )
    )
