"""
CRUD Operations Layer
ShopSight AI
"""

from datetime import datetime

from sqlalchemy import desc
from sqlalchemy import func

from app.database.models import (
    Product,
    PriceHistory
)


# ==========================================================
# CREATE PRODUCT
# ==========================================================

def create_product(db, product_data):
    """
    Create a single product.
    """

    product = Product(**product_data)

    db.add(product)

    db.commit()

    db.refresh(product)

    return product


# ==========================================================
# BULK INSERT PRODUCTS
# ==========================================================

def bulk_insert_products(db, products):
    """
    Insert multiple products.
    """

    inserted = 0
    updated = 0

    for item in products:

        existing = db.query(Product).filter(
            Product.product_url == item["product_url"]
        ).first()

        if existing:

            update_product_price(
                db,
                existing,
                item
            )

            updated += 1

        else:

            product = Product(**item)

            db.add(product)

            inserted += 1

    db.commit()

    return {
        "inserted": inserted,
        "updated": updated
    }


# ==========================================================
# PRICE CHANGE DETECTION
# ==========================================================

def update_product_price(
    db,
    existing_product,
    new_data
):
    """
    Detect price changes automatically.
    """

    old_price = existing_product.current_price

    new_price = new_data["current_price"]

    if old_price != new_price:

        difference = new_price - old_price

        percentage = 0

        if old_price:
            percentage = (
                difference / old_price
            ) * 100

        history = PriceHistory(
            product_id=existing_product.id,

            old_price=old_price,

            new_price=new_price,

            price_difference=difference,

            percentage_change=percentage
        )

        db.add(history)

        existing_product.current_price = new_price

        for field in (
            "sku",
            "name",
            "brand",
            "category",
            "original_price",
            "rating",
            "review_count",
            "stock_status",
            "is_available",
            "image_url",
            "source_website",
            "description",
            "tags",
        ):
            if field in new_data:
                setattr(
                    existing_product,
                    field,
                    new_data[field]
                )

        existing_product.discount_percentage = (
            new_data.get(
                "discount_percentage",
                existing_product.discount_percentage
            )
        )

        existing_product.last_scraped = (
            datetime.utcnow()
        )

    return existing_product


# ==========================================================
# GET PRODUCT
# ==========================================================

def get_product_by_id(
    db,
    product_id
):
    return (
        db.query(Product)
        .filter(Product.id == product_id)
        .first()
    )


# ==========================================================
# GET ALL PRODUCTS
# ==========================================================

def get_all_products(
    db,
    skip=0,
    limit=50
):
    return (
        db.query(Product)
        .offset(skip)
        .limit(limit)
        .all()
    )


# ==========================================================
# SEARCH PRODUCTS
# ==========================================================

def search_products(
    db,
    keyword
):
    return (
        db.query(Product)
        .filter(
            Product.name.ilike(
                f"%{keyword}%"
            )
        )
        .all()
    )


# ==========================================================
# FILTER BY CATEGORY
# ==========================================================

def filter_by_category(
    db,
    category
):
    return (
        db.query(Product)
        .filter(
            Product.category == category
        )
        .all()
    )


# ==========================================================
# FILTER BY RATING
# ==========================================================

def filter_by_rating(
    db,
    min_rating
):
    return (
        db.query(Product)
        .filter(
            Product.rating >= min_rating
        )
        .all()
    )


# ==========================================================
# FILTER BY PRICE RANGE
# ==========================================================

def filter_by_price(
    db,
    min_price,
    max_price
):
    return (
        db.query(Product)
        .filter(
            Product.current_price >= min_price,
            Product.current_price <= max_price
        )
        .all()
    )


# ==========================================================
# TOP DISCOUNT PRODUCTS
# ==========================================================

def get_top_discounts(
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


# ==========================================================
# TOP RATED PRODUCTS
# ==========================================================

def get_top_rated(
    db,
    limit=10
):
    return (
        db.query(Product)
        .order_by(
            desc(Product.rating)
        )
        .limit(limit)
        .all()
    )


# ==========================================================
# PRODUCT COUNT
# ==========================================================

def get_product_count(db):

    return (
        db.query(Product)
        .count()
    )


# ==========================================================
# CATEGORY STATS
# ==========================================================

def category_statistics(db):

    return (
        db.query(
            Product.category,

            func.count(Product.id),

            func.avg(
                Product.current_price
            ),

            func.avg(
                Product.rating
            )
        )
        .group_by(Product.category)
        .all()
    )


# ==========================================================
# DASHBOARD METRICS
# ==========================================================

def dashboard_metrics(db):

    total_products = (
        db.query(Product).count()
    )

    avg_price = (
        db.query(
            func.avg(
                Product.current_price
            )
        ).scalar()
    )

    avg_rating = (
        db.query(
            func.avg(
                Product.rating
            )
        ).scalar()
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


# ==========================================================
# DELETE PRODUCT
# ==========================================================

def delete_product(
    db,
    product_id
):
    product = get_product_by_id(
        db,
        product_id
    )

    if not product:
        return False

    db.delete(product)

    db.commit()

    return True
