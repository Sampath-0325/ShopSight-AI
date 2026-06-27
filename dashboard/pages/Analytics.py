"""
Analytics Dashboard
ShopSight AI
"""

import requests
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# ==========================================================
# PAGE CONFIG
# ==========================================================

st.set_page_config(
    page_title="Analytics",
    page_icon="📊",
    layout="wide"
)

API_BASE = "http://localhost:8000/api"

st.title("📊 Analytics & Business Intelligence")
st.caption(
    "Executive Insights, Market Trends & Product Intelligence"
)

# ==========================================================
# API HELPER
# ==========================================================

@st.cache_data(ttl=60)
def fetch(endpoint):

    try:

        response = requests.get(
            f"{API_BASE}{endpoint}"
        )

        return response.json()

    except:

        return {}

# ==========================================================
# KPI SECTION
# ==========================================================

kpis = fetch(
    "/analytics/executive-kpis"
)

market_health = fetch(
    "/analytics/market-health"
)

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(
        "Products",
        kpis.get(
            "products",
            0
        )
    )

with col2:

    st.metric(
        "Categories",
        kpis.get(
            "categories",
            0
        )
    )

with col3:

    st.metric(
        "Avg Rating",
        kpis.get(
            "average_rating",
            0
        )
    )

with col4:

    st.metric(
        "Avg Discount %",
        kpis.get(
            "average_discount",
            0
        )
    )

# ==========================================================
# MARKET HEALTH GAUGE
# ==========================================================

st.divider()

st.subheader(
    "🏥 Market Health Index"
)

health_score = market_health.get(
    "market_health_index",
    0
)

gauge = go.Figure(

    go.Indicator(

        mode="gauge+number",

        value=health_score,

        title={
            "text":
            "Market Health Score"
        },

        gauge={

            "axis": {
                "range": [0, 100]
            },

            "bar": {
                "color": "green"
            },

            "steps": [

                {
                    "range": [0, 40],
                    "color": "red"
                },

                {
                    "range": [40, 70],
                    "color": "orange"
                },

                {
                    "range": [70, 100],
                    "color": "lightgreen"
                }
            ]
        }
    )
)

st.plotly_chart(
    gauge,
    use_container_width=True
)

# ==========================================================
# CATEGORY LEADERS
# ==========================================================

st.divider()

st.subheader(
    "🏆 Category Leaders"
)

leaders = fetch(
    "/analytics/category-leaders"
)

if leaders:

    df = pd.DataFrame(
        leaders
    )

    fig = px.bar(

        df,

        x="category",

        y="average_rating",

        color="average_rating",

        title="Average Rating by Category"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ==========================================================
# PRICE SEGMENTS
# ==========================================================

st.divider()

st.subheader(
    "💰 Price Segmentation"
)

segments = fetch(
    "/analytics/price-segments"
)

if segments:

    segment_df = pd.DataFrame({

        "Segment":
            list(
                segments.keys()
            ),

        "Products":
            list(
                segments.values()
            )
    })

    fig = px.pie(

        segment_df,

        names="Segment",

        values="Products",

        hole=0.4,

        title="Market Segmentation"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ==========================================================
# DISCOUNT DISTRIBUTION
# ==========================================================

st.divider()

st.subheader(
    "🎯 Discount Distribution"
)

discount_data = fetch(
    "/analytics/discount-distribution"
)

if discount_data:

    discount_df = pd.DataFrame({

        "Range":
            list(
                discount_data.keys()
            ),

        "Count":
            list(
                discount_data.values()
            )
    })

    fig = px.bar(

        discount_df,

        x="Range",

        y="Count",

        title="Products by Discount Range"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ==========================================================
# TOP BRANDS
# ==========================================================

st.divider()

st.subheader(
    "🏢 Top Brands"
)

brands = fetch(
    "/analytics/top-brands"
)

if brands:

    brand_df = pd.DataFrame(
        brands
    )

    fig = px.bar(

        brand_df,

        x="brand",

        y="products",

        color="products",

        title="Top Brands"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ==========================================================
# DEAL OF THE DAY
# ==========================================================

st.divider()

st.subheader(
    "🔥 Deal Of The Day"
)

deal = fetch(
    "/analytics/deal-of-the-day"
)

if deal:

    if "product" in deal:

        product = deal["product"]

        st.success(
            f"""
            🛍️ {product['name']}
            
            ⭐ Rating: {product['rating']}
            
            💰 Price: {product['current_price']}
            
            🎯 Discount: {product['discount_percentage']}%
            
            """
        )

# ==========================================================
# MARKET OPPORTUNITIES
# ==========================================================

st.divider()

st.subheader(
    "🚀 Market Opportunities"
)

opportunities = fetch(
    "/analytics/market-opportunities"
)

if opportunities:

    opportunity_df = pd.DataFrame(
        opportunities
    )

    st.dataframe(

        opportunity_df,

        use_container_width=True,

        height=300
    )

# ==========================================================
# CATEGORY ANALYTICS TABLE
# ==========================================================

st.divider()

st.subheader(
    "📋 Category Intelligence"
)

ratings = fetch(
    "/analytics/category-ratings"
)

if ratings:

    ratings_df = pd.DataFrame(
        ratings
    )

    st.dataframe(

        ratings_df,

        use_container_width=True
    )

# ==========================================================
# FOOTER
# ==========================================================

st.divider()

st.caption(
    "ShopSight AI | Analytics Intelligence Layer"
)