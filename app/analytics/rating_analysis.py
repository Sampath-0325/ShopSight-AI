"""
Advanced Rating Analytics Engine
ShopSight AI
"""

from sqlalchemy import func
from sqlalchemy import desc

from app.database.models import Product


class RatingAnalyzer:

    # =====================================================
    # PRODUCT QUALITY SCORE
    # =====================================================

    def quality_score(
        self,
        rating,
        review_count
    ):
        """
        Weighted Quality Score

        Rating      -> 70%
        Reviews     -> 30%
        """

        rating_score = (
            (rating / 5) * 70
        )

        review_score = min(
            review_count / 50,
            30
        )

        return round(
            rating_score + review_score,
            2
        )

    # =====================================================
    # TOP RATED PRODUCTS
    # =====================================================

    def top_rated_products(
        self,
        db,
        limit=20
    ):

        return (

            db.query(Product)

            .order_by(
                desc(Product.rating)
            )

            .limit(limit)

            .all()
        )

    # =====================================================
    # MOST REVIEWED PRODUCTS
    # =====================================================

    def most_reviewed_products(
        self,
        db,
        limit=20
    ):

        return (

            db.query(Product)

            .order_by(
                desc(Product.review_count)
            )

            .limit(limit)

            .all()
        )

    # =====================================================
    # BEST QUALITY PRODUCTS
    # =====================================================

    def best_quality_products(
        self,
        db,
        limit=20
    ):

        products = db.query(Product).all()

        results = []

        for product in products:

            score = self.quality_score(

                product.rating,

                product.review_count
            )

            results.append({

                "product": product,

                "quality_score": score
            })

        results.sort(

            key=lambda x:
            x["quality_score"],

            reverse=True
        )

        return results[:limit]

    # =====================================================
    # CATEGORY RATING ANALYSIS
    # =====================================================

    def category_rating_analysis(
        self,
        db
    ):

        results = (

            db.query(

                Product.category,

                func.avg(
                    Product.rating
                ),

                func.max(
                    Product.rating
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

        analytics = []

        for row in results:

            analytics.append({

                "category":
                    row[0],

                "average_rating":
                    round(
                        row[1] or 0,
                        2
                    ),

                "highest_rating":
                    round(
                        row[2] or 0,
                        2
                    ),

                "total_products":
                    row[3]
            })

        return analytics

    # =====================================================
    # RATING DISTRIBUTION
    # =====================================================

    def rating_distribution(
        self,
        db
    ):

        products = db.query(Product).all()

        distribution = {

            "1 Star": 0,
            "2 Star": 0,
            "3 Star": 0,
            "4 Star": 0,
            "5 Star": 0
        }

        for product in products:

            rating = round(
                product.rating or 0
            )

            if rating <= 1:
                distribution["1 Star"] += 1

            elif rating == 2:
                distribution["2 Star"] += 1

            elif rating == 3:
                distribution["3 Star"] += 1

            elif rating == 4:
                distribution["4 Star"] += 1

            else:
                distribution["5 Star"] += 1

        return distribution

    # =====================================================
    # RECOMMENDED PRODUCTS
    # =====================================================

    def recommended_products(
        self,
        db,
        min_rating=4,
        min_reviews=10
    ):

        return (

            db.query(Product)

            .filter(

                Product.rating
                >= min_rating,

                Product.review_count
                >= min_reviews
            )

            .all()
        )

    # =====================================================
    # LOW QUALITY PRODUCTS
    # =====================================================

    def low_quality_products(
        self,
        db
    ):

        return (

            db.query(Product)

            .filter(
                Product.rating < 3
            )

            .all()
        )

    # =====================================================
    # HIGHEST RATED CATEGORY
    # =====================================================

    def highest_rated_category(
        self,
        db
    ):

        categories = (
            self.category_rating_analysis(
                db
            )
        )

        if not categories:
            return None

        return max(

            categories,

            key=lambda x:
            x["average_rating"]
        )

    # =====================================================
    # PRODUCT HEALTH INDEX
    # =====================================================

    def product_health_index(
        self,
        db
    ):

        products = db.query(Product).all()

        if not products:

            return 0

        total_score = 0

        for product in products:

            total_score += (
                product.rating or 0
            )

        return round(

            (
                total_score
                /
                len(products)
            )
            * 20,

            2
        )

    # =====================================================
    # DASHBOARD SUMMARY
    # =====================================================

    def dashboard_summary(
        self,
        db
    ):

        total_products = (
            db.query(Product).count()
        )

        avg_rating = (

            db.query(

                func.avg(
                    Product.rating
                )
            )

            .scalar()
        )

        max_rating = (

            db.query(

                func.max(
                    Product.rating
                )
            )

            .scalar()
        )

        return {

            "total_products":
                total_products,

            "average_rating":
                round(
                    avg_rating or 0,
                    2
                ),

            "highest_rating":
                round(
                    max_rating or 0,
                    2
                ),

            "health_index":
                self.product_health_index(
                    db
                )
        }