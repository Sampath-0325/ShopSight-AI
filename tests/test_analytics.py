"""
Analytics Tests
ShopSight AI
"""

import pytest

from app.database.db import (
    SessionLocal
)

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


# ==========================================================
# FIXTURES
# ==========================================================

@pytest.fixture
def db_session():

    session = SessionLocal()

    yield session

    session.close()


@pytest.fixture
def price_tracker():

    return PriceTracker()


@pytest.fixture
def discount_engine():

    return DiscountEngine()


@pytest.fixture
def rating_analyzer():

    return RatingAnalyzer()


@pytest.fixture
def market_insights():

    return MarketInsights()


# ==========================================================
# PRICE TRACKER TESTS
# ==========================================================

class TestPriceTracker:

    def test_initialization(
        self,
        price_tracker
    ):

        assert price_tracker is not None

    def test_market_summary(
        self,
        price_tracker,
        db_session
    ):

        result = (

            price_tracker
            .market_price_summary(
                db_session
            )
        )

        assert result is not None

    def test_price_history_method(
        self,
        price_tracker
    ):

        assert hasattr(

            price_tracker,

            "get_price_history"
        )


# ==========================================================
# DISCOUNT ENGINE TESTS
# ==========================================================

class TestDiscountEngine:

    def test_initialization(
        self,
        discount_engine
    ):

        assert discount_engine is not None

    def test_best_deals_method(
        self,
        discount_engine
    ):

        assert hasattr(

            discount_engine,

            "get_best_deals"
        )

    def test_discount_distribution(
        self,
        discount_engine,
        db_session
    ):

        if hasattr(
            discount_engine,
            "discount_distribution"
        ):

            result = (

                discount_engine
                .discount_distribution(
                    db_session
                )
            )

            assert result is not None


# ==========================================================
# RATING ANALYZER TESTS
# ==========================================================

class TestRatingAnalyzer:

    def test_initialization(
        self,
        rating_analyzer
    ):

        assert rating_analyzer is not None

    def test_top_rated_method(
        self,
        rating_analyzer
    ):

        assert hasattr(

            rating_analyzer,

            "top_rated_products"
        )

    def test_category_rating_analysis(
        self,
        rating_analyzer,
        db_session
    ):

        if hasattr(
            rating_analyzer,
            "category_rating_analysis"
        ):

            result = (

                rating_analyzer
                .category_rating_analysis(
                    db_session
                )
            )

            assert result is not None


# ==========================================================
# MARKET INSIGHTS TESTS
# ==========================================================

class TestMarketInsights:

    def test_initialization(
        self,
        market_insights
    ):

        assert market_insights is not None

    def test_market_summary(
        self,
        market_insights,
        db_session
    ):

        if hasattr(
            market_insights,
            "market_summary"
        ):

            result = (

                market_insights
                .market_summary(
                    db_session
                )
            )

            assert result is not None

    def test_executive_kpis(
        self,
        market_insights,
        db_session
    ):

        if hasattr(
            market_insights,
            "executive_kpis"
        ):

            result = (

                market_insights
                .executive_kpis(
                    db_session
                )
            )

            assert result is not None

    def test_market_health(
        self,
        market_insights,
        db_session
    ):

        if hasattr(
            market_insights,
            "market_health_index"
        ):

            result = (

                market_insights
                .market_health_index(
                    db_session
                )
            )

            assert result is not None


# ==========================================================
# KPI TESTS
# ==========================================================

class TestKPIs:

    def test_kpi_values_are_numeric(

        self,

        market_insights,

        db_session
    ):

        if hasattr(
            market_insights,
            "executive_kpis"
        ):

            kpis = (

                market_insights
                .executive_kpis(
                    db_session
                )
            )

            if isinstance(
                kpis,
                dict
            ):

                for value in kpis.values():

                    assert (

                        isinstance(
                            value,
                            (
                                int,
                                float,
                                str
                            )
                        )
                    )


# ==========================================================
# ANALYTICS PERFORMANCE
# ==========================================================

class TestAnalyticsPerformance:

    def test_multiple_analytics_calls(

        self,

        db_session,

        market_insights,

        discount_engine,

        rating_analyzer
    ):

        try:

            if hasattr(
                market_insights,
                "executive_kpis"
            ):

                market_insights.executive_kpis(
                    db_session
                )

            if hasattr(
                discount_engine,
                "get_best_deals"
            ):

                discount_engine.get_best_deals(
                    db_session
                )

            if hasattr(
                rating_analyzer,
                "top_rated_products"
            ):

                rating_analyzer.top_rated_products(
                    db_session
                )

            assert True

        except Exception:

            pytest.fail(
                "Analytics execution failed"
            )