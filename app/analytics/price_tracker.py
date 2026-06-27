"""
Advanced Price Analytics Engine
ShopSight AI
"""

from statistics import mean
from statistics import stdev

from sqlalchemy import func
from sqlalchemy import desc

from app.database.models import (
    Product,
    PriceHistory
)


class PriceTracker:

    # =====================================================
    # PRICE HISTORY
    # =====================================================

    def get_price_history(
        self,
        db,
        product_id
    ):

        return (

            db.query(PriceHistory)

            .filter(
                PriceHistory.product_id
                == product_id
            )

            .order_by(
                PriceHistory.detected_at
            )

            .all()
        )

    # =====================================================
    # CURRENT PRICE
    # =====================================================

    def get_current_price(
        self,
        db,
        product_id
    ):

        product = (

            db.query(Product)

            .filter(
                Product.id == product_id
            )

            .first()
        )

        if not product:
            return None

        return product.current_price

    # =====================================================
    # LOWEST PRICE
    # =====================================================

    def get_lowest_price(
        self,
        db,
        product_id
    ):

        result = (

            db.query(
                func.min(
                    PriceHistory.new_price
                )
            )

            .filter(
                PriceHistory.product_id
                == product_id
            )

            .scalar()
        )

        return result

    # =====================================================
    # HIGHEST PRICE
    # =====================================================

    def get_highest_price(
        self,
        db,
        product_id
    ):

        result = (

            db.query(
                func.max(
                    PriceHistory.new_price
                )
            )

            .filter(
                PriceHistory.product_id
                == product_id
            )

            .scalar()
        )

        return result

    # =====================================================
    # AVERAGE PRICE
    # =====================================================

    def get_average_price(
        self,
        db,
        product_id
    ):

        result = (

            db.query(
                func.avg(
                    PriceHistory.new_price
                )
            )

            .filter(
                PriceHistory.product_id
                == product_id
            )

            .scalar()
        )

        return round(
            result or 0,
            2
        )

    # =====================================================
    # PRICE VOLATILITY
    # =====================================================

    def get_price_volatility(
        self,
        db,
        product_id
    ):

        prices = [

            item.new_price

            for item in

            self.get_price_history(
                db,
                product_id
            )
        ]

        if len(prices) < 2:

            return 0

        return round(
            stdev(prices),
            2
        )

    # =====================================================
    # MOVING AVERAGE
    # =====================================================

    def moving_average(
        self,
        db,
        product_id,
        window=5
    ):

        prices = [

            item.new_price

            for item in

            self.get_price_history(
                db,
                product_id
            )
        ]

        if len(prices) < window:

            return []

        averages = []

        for i in range(
            len(prices)
            - window + 1
        ):

            avg = mean(
                prices[
                    i:i+window
                ]
            )

            averages.append(
                round(avg, 2)
            )

        return averages

    # =====================================================
    # PRICE DROP DETECTION
    # =====================================================

    def detect_price_drop(
        self,
        db,
        product_id,
        threshold=10
    ):

        history = self.get_price_history(
            db,
            product_id
        )

        if len(history) < 2:

            return None

        latest = history[-1]

        if latest.percentage_change <= -threshold:

            return {

                "product_id":
                    product_id,

                "drop_percentage":
                    abs(
                        latest.percentage_change
                    ),

                "old_price":
                    latest.old_price,

                "new_price":
                    latest.new_price
            }

        return None

    # =====================================================
    # TOP PRICE DROPS
    # =====================================================

    def top_price_drops(
        self,
        db,
        limit=10
    ):

        return (

            db.query(
                PriceHistory
            )

            .join(Product)

            .order_by(
                PriceHistory.percentage_change
            )

            .limit(limit)

            .all()
        )

    # =====================================================
    # DASHBOARD TREND DATA
    # =====================================================

    def trend_chart_data(
        self,
        db,
        product_id
    ):

        history = self.get_price_history(
            db,
            product_id
        )

        return {

            "dates": [

                item.detected_at.strftime(
                    "%Y-%m-%d"
                )

                for item in history
            ],

            "prices": [

                item.new_price

                for item in history
            ]
        }

    # =====================================================
    # MARKET SUMMARY
    # =====================================================

    def market_price_summary(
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

        max_price = (

            db.query(
                func.max(
                    Product.current_price
                )
            )

            .scalar()
        )

        min_price = (

            db.query(
                func.min(
                    Product.current_price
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

            "highest_price":
                round(
                    max_price or 0,
                    2
                ),

            "lowest_price":
                round(
                    min_price or 0,
                    2
                )
        }

    # =====================================================
    # TOP EXPENSIVE PRODUCTS
    # =====================================================

    def most_expensive_products(
        self,
        db,
        limit=10
    ):

        return (

            db.query(Product)

            .order_by(
                desc(
                    Product.current_price
                )
            )

            .limit(limit)

            .all()
        )
