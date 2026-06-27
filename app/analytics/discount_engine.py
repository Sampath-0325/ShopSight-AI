"""
Advanced Discount Intelligence Engine
ShopSight AI
"""

from sqlalchemy import func
from sqlalchemy import desc

from app.database.models import Product


class DiscountEngine:

    # =====================================================
    # DISCOUNT PERCENTAGE
    # =====================================================

    def calculate_discount_percentage(
        self,
        original_price,
        current_price
    ):

        if not original_price:
            return 0

        if original_price <= 0:
            return 0

        return round(

            (
                (
                    original_price
                    -
                    current_price
                )
                /
                original_price
            )
            * 100,

            2
        )

    # =====================================================
    # DEAL SCORE
    # =====================================================

    def calculate_deal_score(
        self,
        discount_percentage,
        rating,
        review_count
    ):
        """
        Weighted scoring model

        Discount  -> 50%
        Rating    -> 30%
        Reviews   -> 20%
        """

        discount_score = (
            discount_percentage * 0.5
        )

        rating_score = (
            (rating / 5) * 30
        )

        review_score = min(
            review_count / 100,
            20
        )

        return round(

            discount_score
            +
            rating_score
            +
            review_score,

            2
        )

    # =====================================================
    # BEST DEALS
    # =====================================================

    def get_best_deals(
        self,
        db,
        limit=20
    ):

        products = (

            db.query(Product)

            .filter(
                Product.discount_percentage > 0
            )

            .all()
        )

        deals = []

        for product in products:

            score = self.calculate_deal_score(

                product.discount_percentage,

                product.rating,

                product.review_count
            )

            deals.append({

                "product": product,

                "deal_score": score
            })

        deals.sort(

            key=lambda x: x["deal_score"],

            reverse=True
        )

        return deals[:limit]

    # =====================================================
    # TOP DISCOUNTS
    # =====================================================

    def top_discounted_products(
        self,
        db,
        limit=10
    ):

        return (

            db.query(Product)

            .order_by(

                desc(
                    Product.discount_percentage
                )
            )

            .limit(limit)

            .all()
        )

    # =====================================================
    # FLASH SALE DETECTION
    # =====================================================

    def detect_flash_sales(
        self,
        db,
        threshold=50
    ):

        return (

            db.query(Product)

            .filter(

                Product.discount_percentage
                >= threshold
            )

            .all()
        )

    # =====================================================
    # CATEGORY DISCOUNT ANALYSIS
    # =====================================================

    def category_discount_analysis(
        self,
        db
    ):

        results = (

            db.query(

                Product.category,

                func.avg(
                    Product.discount_percentage
                ),

                func.max(
                    Product.discount_percentage
                ),

                func.count(
                    Product.id
                )
            )

            .group_by(
                Product.category
            )

            .all()
        )

        categories = []

        for row in results:

            categories.append({

                "category":
                    row[0],

                "average_discount":
                    round(
                        row[1] or 0,
                        2
                    ),

                "maximum_discount":
                    round(
                        row[2] or 0,
                        2
                    ),

                "total_products":
                    row[3]
            })

        return categories

    # =====================================================
    # BARGAIN FINDER
    # =====================================================

    def find_bargains(
        self,
        db,
        min_rating=4,
        min_discount=20
    ):

        return (

            db.query(Product)

            .filter(

                Product.rating
                >= min_rating,

                Product.discount_percentage
                >= min_discount
            )

            .all()
        )

    # =====================================================
    # DEAL OF THE DAY
    # =====================================================

    def deal_of_the_day(
        self,
        db
    ):

        deals = self.get_best_deals(
            db,
            limit=1
        )

        if not deals:
            return None

        return deals[0]

    # =====================================================
    # DISCOUNT DISTRIBUTION
    # =====================================================

    def discount_distribution(
        self,
        db
    ):

        products = (

            db.query(Product)

            .all()
        )

        distribution = {

            "0-10": 0,

            "10-20": 0,

            "20-30": 0,

            "30-40": 0,

            "40-50": 0,

            "50+": 0
        }

        for product in products:

            discount = (
                product.discount_percentage
                or 0
            )

            if discount < 10:
                distribution["0-10"] += 1

            elif discount < 20:
                distribution["10-20"] += 1

            elif discount < 30:
                distribution["20-30"] += 1

            elif discount < 40:
                distribution["30-40"] += 1

            elif discount < 50:
                distribution["40-50"] += 1

            else:
                distribution["50+"] += 1

        return distribution

    # =====================================================
    # MARKET SAVINGS
    # =====================================================

    def total_market_savings(
        self,
        db
    ):

        products = (
            db.query(Product).all()
        )

        total_savings = 0

        for product in products:

            if (
                product.original_price
                and
                product.current_price
            ):

                total_savings += (

                    product.original_price
                    -
                    product.current_price
                )

        return round(
            total_savings,
            2
        )

    # =====================================================
    # DISCOUNT SUMMARY
    # =====================================================

    def discount_summary(
        self,
        db
    ):

        total_products = (
            db.query(Product).count()
        )

        avg_discount = (

            db.query(

                func.avg(
                    Product.discount_percentage
                )
            )

            .scalar()
        )

        highest_discount = (

            db.query(

                func.max(
                    Product.discount_percentage
                )
            )

            .scalar()
        )

        return {

            "total_products":
                total_products,

            "average_discount":
                round(
                    avg_discount or 0,
                    2
                ),

            "highest_discount":
                round(
                    highest_discount or 0,
                    2
                )
        }