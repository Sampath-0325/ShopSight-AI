"""
Market Intelligence & Business Analytics Engine
ShopSight AI
"""

from sqlalchemy import func
from sqlalchemy import desc

from app.database.models import (
    Product,
    CompetitorProduct
)


class MarketInsights:

    # =====================================================
    # OVERALL MARKET SUMMARY
    # =====================================================

    def market_summary(
        self,
        db
    ):

        total_products = (
            db.query(Product)
            .count()
        )

        avg_price = (
            db.query(
                func.avg(
                    Product.current_price
                )
            )
            .scalar()
        )

        avg_rating = (
            db.query(
                func.avg(
                    Product.rating
                )
            )
            .scalar()
        )

        return {

            "total_products":
                total_products,

            "average_price":
                round(
                    avg_price or 0,
                    2
                ),

            "average_rating":
                round(
                    avg_rating or 0,
                    2
                )
        }

    # =====================================================
    # CATEGORY LEADERS
    # =====================================================

    def category_leaders(
        self,
        db
    ):

        results = (

            db.query(

                Product.category,

                func.avg(
                    Product.rating
                ).label(
                    "avg_rating"
                ),

                func.count(
                    Product.id
                ).label(
                    "total_products"
                )
            )

            .group_by(
                Product.category
            )

            .order_by(
                desc("avg_rating")
            )

            .all()
        )

        return [

            {

                "category":
                    item.category,

                "average_rating":
                    round(
                        item.avg_rating or 0,
                        2
                    ),

                "total_products":
                    item.total_products
            }

            for item in results
        ]

    # =====================================================
    # PRICE SEGMENTATION
    # =====================================================

    def price_segmentation(
        self,
        db
    ):

        products = (
            db.query(Product)
            .all()
        )

        segments = {

            "Budget": 0,
            "Mid Range": 0,
            "Premium": 0,
            "Luxury": 0
        }

        for product in products:

            price = (
                product.current_price
                or 0
            )

            if price < 20:

                segments["Budget"] += 1

            elif price < 50:

                segments["Mid Range"] += 1

            elif price < 100:

                segments["Premium"] += 1

            else:

                segments["Luxury"] += 1

        return segments

    # =====================================================
    # CATEGORY PRICE ANALYSIS
    # =====================================================

    def category_price_analysis(
        self,
        db
    ):

        results = (

            db.query(

                Product.category,

                func.avg(
                    Product.current_price
                ),

                func.max(
                    Product.current_price
                ),

                func.min(
                    Product.current_price
                )
            )

            .group_by(
                Product.category
            )

            .all()
        )

        analytics = []

        for row in results:

            analytics.append({

                "category":
                    row[0],

                "average_price":
                    round(
                        row[1] or 0,
                        2
                    ),

                "highest_price":
                    round(
                        row[2] or 0,
                        2
                    ),

                "lowest_price":
                    round(
                        row[3] or 0,
                        2
                    )
            })

        return analytics

    # =====================================================
    # MOST POPULAR PRODUCTS
    # =====================================================

    def most_popular_products(
        self,
        db,
        limit=10
    ):

        return (

            db.query(Product)

            .order_by(
                desc(
                    Product.review_count
                )
            )

            .limit(limit)

            .all()
        )

    # =====================================================
    # MARKET OPPORTUNITIES
    # =====================================================

    def market_opportunities(
        self,
        db
    ):

        products = (

            db.query(Product)

            .filter(
                Product.rating >= 4
            )

            .filter(
                Product.discount_percentage
                >= 20
            )

            .all()
        )

        opportunities = []

        for product in products:

            opportunities.append({

                "name":
                    product.name,

                "rating":
                    product.rating,

                "discount":
                    product.discount_percentage,

                "price":
                    product.current_price
            })

        return opportunities

    # =====================================================
    # COMPETITOR ANALYSIS
    # =====================================================

    def competitor_analysis(
        self,
        db
    ):

        competitors = (
            db.query(
                CompetitorProduct
            )
            .all()
        )

        results = []

        for item in competitors:

            results.append({

                "product":
                    item.product_name,

                "source":
                    item.source_website,

                "price":
                    item.price,

                "rating":
                    item.rating
            })

        return results

    # =====================================================
    # TOP BRANDS
    # =====================================================

    def top_brands(
        self,
        db,
        limit=10
    ):

        results = (

            db.query(

                Product.brand,

                func.count(
                    Product.id
                ).label(
                    "count"
                )
            )

            .group_by(
                Product.brand
            )

            .order_by(
                desc("count")
            )

            .limit(limit)

            .all()
        )

        return [

            {

                "brand":
                    item.brand,

                "products":
                    item.count
            }

            for item in results
        ]

    # =====================================================
    # EXECUTIVE KPI DASHBOARD
    # =====================================================

    def executive_kpis(
        self,
        db
    ):

        total_products = (
            db.query(Product)
            .count()
        )

        avg_rating = (
            db.query(
                func.avg(
                    Product.rating
                )
            )
            .scalar()
        )

        avg_discount = (
            db.query(
                func.avg(
                    Product.discount_percentage
                )
            )
            .scalar()
        )

        total_categories = (

            db.query(
                Product.category
            )

            .distinct()

            .count()
        )

        return {

            "products":
                total_products,

            "categories":
                total_categories,

            "average_rating":
                round(
                    avg_rating or 0,
                    2
                ),

            "average_discount":
                round(
                    avg_discount or 0,
                    2
                )
        }

    # =====================================================
    # MARKET HEALTH INDEX
    # =====================================================

    def market_health_index(
        self,
        db
    ):

        avg_rating = (

            db.query(
                func.avg(
                    Product.rating
                )
            )
            .scalar()
        )

        avg_discount = (

            db.query(
                func.avg(
                    Product.discount_percentage
                )
            )
            .scalar()
        )

        rating_score = (
            (avg_rating or 0)
            * 15
        )

        discount_score = (
            (avg_discount or 0)
            * 0.5
        )

        score = (
            rating_score
            +
            discount_score
        )

        return round(
            min(score, 100),
            2
        )