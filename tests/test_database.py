"""
Database Tests
ShopSight AI
"""

import pytest

from app.database.db import (
    SessionLocal,
    initialize_database
)

from app.database.models import Product


# ==========================================================
# DATABASE INITIALIZATION
# ==========================================================

class TestDatabaseInitialization:

    def test_database_initialization(self):

        initialize_database()

        assert True

    def test_session_creation(self):

        session = SessionLocal()

        assert session is not None

        session.close()


# ==========================================================
# PRODUCT CRUD TESTS
# ==========================================================

class TestProductCRUD:

    def setup_method(self):

        self.session = SessionLocal()

    def teardown_method(self):

        self.session.close()

    def test_create_product(self):

        product = Product(

            name="Test Product",

            category="Testing",

            current_price=100,

            rating=4.5,

            review_count=50,

            source_website="Test"
        )

        self.session.add(product)

        self.session.commit()

        self.session.refresh(product)

        assert product.id is not None

        self.session.delete(product)

        self.session.commit()

    def test_read_product(self):

        product = Product(

            name="Read Product",

            category="Testing",

            current_price=200
        )

        self.session.add(product)

        self.session.commit()

        fetched = (

            self.session.query(Product)

            .filter_by(
                name="Read Product"
            )

            .first()
        )

        assert fetched is not None

        assert (
            fetched.name
            ==
            "Read Product"
        )

        self.session.delete(fetched)

        self.session.commit()

    def test_update_product(self):

        product = Product(

            name="Update Product",

            current_price=100
        )

        self.session.add(product)

        self.session.commit()

        product.current_price = 150

        self.session.commit()

        updated = (

            self.session.query(Product)

            .filter_by(
                name="Update Product"
            )

            .first()
        )

        assert (
            updated.current_price
            == 150
        )

        self.session.delete(updated)

        self.session.commit()

    def test_delete_product(self):

        product = Product(

            name="Delete Product",

            current_price=100
        )

        self.session.add(product)

        self.session.commit()

        self.session.delete(product)

        self.session.commit()

        deleted = (

            self.session.query(Product)

            .filter_by(
                name="Delete Product"
            )

            .first()
        )

        assert deleted is None


# ==========================================================
# QUERY TESTS
# ==========================================================

class TestDatabaseQueries:

    def setup_method(self):

        self.session = SessionLocal()

    def teardown_method(self):

        self.session.close()

    def test_count_products(self):

        count = (

            self.session.query(Product)

            .count()
        )

        assert count >= 0

    def test_filter_products(self):

        products = (

            self.session.query(Product)

            .limit(5)

            .all()
        )

        assert isinstance(
            products,
            list
        )

    def test_product_fields(self):

        product = Product(

            name="Validation Product",

            current_price=100
        )

        assert hasattr(
            product,
            "name"
        )

        assert hasattr(
            product,
            "current_price"
        )


# ==========================================================
# PERFORMANCE TESTS
# ==========================================================

class TestPerformance:

    def setup_method(self):

        self.session = SessionLocal()

    def teardown_method(self):

        self.session.close()

    def test_bulk_query(self):

        products = (

            self.session.query(Product)

            .limit(100)

            .all()
        )

        assert products is not None

    def test_database_response(self):

        result = (

            self.session.query(Product)

            .first()
        )

        assert (
            result is None
            or
            isinstance(
                result,
                Product
            )
        )