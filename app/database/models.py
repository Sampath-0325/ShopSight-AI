from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    DateTime,
    ForeignKey,
    Boolean,
    Text,
    JSON
)

from sqlalchemy.orm import relationship
from sqlalchemy.orm import declarative_base

from datetime import datetime

Base = declarative_base()


# ==========================================================
# PRODUCTS
# ==========================================================

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)

    sku = Column(String(100), unique=True)

    name = Column(String(500), nullable=False)

    brand = Column(String(200))

    category = Column(String(200))

    current_price = Column(Float, nullable=False)

    original_price = Column(Float)

    discount_percentage = Column(Float, default=0)

    rating = Column(Float, default=0)

    review_count = Column(Integer, default=0)

    stock_status = Column(String(100))

    is_available = Column(Boolean, default=True)

    image_url = Column(Text)

    product_url = Column(Text, unique=True)

    source_website = Column(String(100))

    description = Column(Text)

    tags = Column(JSON)

    last_scraped = Column(
        DateTime,
        default=datetime.utcnow
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    price_history = relationship(
        "PriceHistory",
        back_populates="product",
        cascade="all, delete-orphan"
    )

    alerts = relationship(
        "PriceAlert",
        back_populates="product",
        cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f"<Product {self.name}>"



# ==========================================================
# PRICE HISTORY
# ==========================================================

class PriceHistory(Base):
    __tablename__ = "price_history"

    id = Column(Integer, primary_key=True)

    product_id = Column(
        Integer,
        ForeignKey("products.id")
    )

    old_price = Column(Float)

    new_price = Column(Float)

    price_difference = Column(Float)

    percentage_change = Column(Float)

    detected_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    product = relationship(
        "Product",
        back_populates="price_history"
    )



# ==========================================================
# SCRAPE LOGS
# ==========================================================

class ScrapeLog(Base):
    __tablename__ = "scrape_logs"

    id = Column(Integer, primary_key=True)

    source = Column(String(100))

    products_found = Column(Integer)

    products_inserted = Column(Integer)

    products_updated = Column(Integer)

    execution_time = Column(Float)

    success = Column(Boolean)

    error_message = Column(Text)

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )



# ==========================================================
# PRICE ALERTS
# ==========================================================

class PriceAlert(Base):
    __tablename__ = "price_alerts"

    id = Column(Integer, primary_key=True)

    product_id = Column(
        Integer,
        ForeignKey("products.id")
    )

    target_price = Column(Float)

    alert_triggered = Column(
        Boolean,
        default=False
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    product = relationship(
        "Product",
        back_populates="alerts"
    )



# ==========================================================
# MARKET INSIGHTS
# ==========================================================

class MarketInsight(Base):
    __tablename__ = "market_insights"

    id = Column(Integer, primary_key=True)

    category = Column(String(100))

    avg_price = Column(Float)

    avg_rating = Column(Float)

    highest_discount = Column(Float)

    total_products = Column(Integer)

    generated_at = Column(
        DateTime,
        default=datetime.utcnow
    )



# ==========================================================
# COMPETITOR ANALYSIS
# ==========================================================

class CompetitorProduct(Base):
    __tablename__ = "competitor_products"

    id = Column(Integer, primary_key=True)

    product_name = Column(String(500))

    source_website = Column(String(100))

    price = Column(Float)

    rating = Column(Float)

    product_url = Column(Text)

    last_checked = Column(
        DateTime,
        default=datetime.utcnow
    )