"""
Products API routes.
"""

from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database.db import get_db
from app.database.models import Product
from app.database.crud import (
    dashboard_metrics,
    filter_by_category,
    filter_by_price,
    filter_by_rating,
    get_all_products,
    get_product_by_id,
    get_top_discounts,
    get_top_rated,
    search_products,
)

router = APIRouter()


def serialize_product(product: Product):
    return {
        "id": product.id,
        "sku": product.sku,
        "name": product.name,
        "title": product.name,
        "brand": product.brand,
        "category": product.category,
        "current_price": product.current_price,
        "original_price": product.original_price,
        "discount_percentage": product.discount_percentage,
        "rating": product.rating,
        "review_count": product.review_count,
        "stock_status": product.stock_status,
        "is_available": product.is_available,
        "image_url": product.image_url,
        "product_url": product.product_url,
        "source_website": product.source_website,
        "description": product.description,
        "tags": product.tags or [],
        "last_scraped": product.last_scraped,
        "created_at": product.created_at,
        "updated_at": product.updated_at,
    }


def serialize_products(products):
    return [
        serialize_product(product)
        for product in products
    ]


@router.get("/")
async def products(
    skip: int = 0,
    limit: int = Query(default=50, ge=1, le=1000),
    db: Session = Depends(get_db),
):
    records = get_all_products(
        db,
        skip=skip,
        limit=limit,
    )

    return {
        "count": len(records),
        "products": serialize_products(records),
    }


@router.get("/search/query")
async def search(
    keyword: str,
    db: Session = Depends(get_db),
):
    results = search_products(
        db,
        keyword,
    )

    return {
        "keyword": keyword,
        "count": len(results),
        "results": serialize_products(results),
        "products": serialize_products(results),
    }


@router.get("/filter/category")
async def category_filter(
    category: str,
    db: Session = Depends(get_db),
):
    records = filter_by_category(
        db,
        category,
    )

    return {
        "category": category,
        "count": len(records),
        "products": serialize_products(records),
    }


@router.get("/filter/rating")
async def rating_filter(
    min_rating: float = 4,
    db: Session = Depends(get_db),
):
    records = filter_by_rating(
        db,
        min_rating,
    )

    return {
        "minimum_rating": min_rating,
        "count": len(records),
        "products": serialize_products(records),
    }


@router.get("/filter/price")
async def price_filter(
    min_price: float,
    max_price: float,
    db: Session = Depends(get_db),
):
    records = filter_by_price(
        db,
        min_price,
        max_price,
    )

    return {
        "range": f"{min_price}-{max_price}",
        "count": len(records),
        "products": serialize_products(records),
    }


@router.get("/top/discounts")
async def top_discounts(
    limit: int = Query(default=10, ge=1, le=100),
    db: Session = Depends(get_db),
):
    records = get_top_discounts(
        db,
        limit,
    )

    return {
        "count": len(records),
        "products": serialize_products(records),
    }


@router.get("/top/rated")
async def top_rated(
    limit: int = Query(default=10, ge=1, le=100),
    db: Session = Depends(get_db),
):
    records = get_top_rated(
        db,
        limit,
    )

    return {
        "count": len(records),
        "products": serialize_products(records),
    }


@router.get("/dashboard/metrics")
async def product_metrics(
    db: Session = Depends(get_db),
):
    return dashboard_metrics(db)


@router.get("/advanced/filter")
async def advanced_filter(
    category: Optional[str] = None,
    min_rating: Optional[float] = None,
    min_price: Optional[float] = None,
    max_price: Optional[float] = None,
    db: Session = Depends(get_db),
):
    records = get_all_products(
        db,
        skip=0,
        limit=1000,
    )

    if category:
        records = [
            product
            for product in records
            if product.category == category
        ]

    if min_rating is not None:
        records = [
            product
            for product in records
            if (product.rating or 0) >= min_rating
        ]

    if min_price is not None:
        records = [
            product
            for product in records
            if (product.current_price or 0) >= min_price
        ]

    if max_price is not None:
        records = [
            product
            for product in records
            if (product.current_price or 0) <= max_price
        ]

    return {
        "count": len(records),
        "products": serialize_products(records),
    }


@router.get("/{product_id}")
async def product_by_id(
    product_id: int,
    db: Session = Depends(get_db),
):
    product = get_product_by_id(
        db,
        product_id,
    )

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found",
        )

    return serialize_product(product)
