"""
ShopSight AI
Executive Dashboard
"""

import requests
import streamlit as st
import plotly.express as px
import pandas as pd

# ==========================================================
# PAGE CONFIG
# ==========================================================

st.set_page_config(
    page_title="ShopSight AI",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================================
# CUSTOM CSS
# ==========================================================

st.markdown(
    """
    <style>

    .main {
        padding-top: 0rem;
    }

    .metric-card {
        background-color: #111827;
        padding: 20px;
        border-radius: 12px;
        text-align: center;
        border: 1px solid #374151;
    }

    .title {
        text-align:center;
        font-size:42px;
        font-weight:bold;
        color:#4F46E5;
    }

    .subtitle {
        text-align:center;
        color:gray;
        margin-bottom:20px;
    }

    </style>
    """,
    unsafe_allow_html=True
)

# ==========================================================
# API URL
# ==========================================================

API_BASE = "http://localhost:8000/api"

# ==========================================================
# HEADER
# ==========================================================

st.markdown(
    """
    <div class="title">
    🛍️ ShopSight AI
    </div>

    <div class="subtitle">
    Product Intelligence & Market Analytics Platform
    </div>
    """,
    unsafe_allow_html=True
)

# ==========================================================
# LOAD KPI DATA
# ==========================================================

def get_kpis():

    try:

        response = requests.get(
            f"{API_BASE}/analytics/executive-kpis"
        )

        return response.json()

    except:

        return {
            "products": 0,
            "categories": 0,
            "average_rating": 0,
            "average_discount": 0
        }

# ==========================================================
# MARKET HEALTH
# ==========================================================

def get_market_health():

    try:

        response = requests.get(
            f"{API_BASE}/analytics/market-health"
        )

        return response.json()

    except:

        return {
            "market_health_index": 0
        }

# ==========================================================
# KPI SECTION
# ==========================================================

kpi_data = get_kpis()

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(
        "Products",
        kpi_data.get(
            "products",
            0
        )
    )

with col2:

    st.metric(
        "Categories",
        kpi_data.get(
            "categories",
            0
        )
    )

with col3:

    st.metric(
        "Avg Rating",
        kpi_data.get(
            "average_rating",
            0
        )
    )

with col4:

    st.metric(
        "Avg Discount %",
        kpi_data.get(
            "average_discount",
            0
        )
    )

st.divider()

# ==========================================================
# MARKET HEALTH
# ==========================================================

health = get_market_health()

market_health = health.get(
    "market_health_index",
    0
)

st.subheader(
    "📊 Market Health Index"
)

st.progress(
    int(
        min(
            market_health,
            100
        )
    )
)

st.metric(
    "Market Health Score",
    f"{market_health}/100"
)

st.divider()

# ==========================================================
# PRICE SEGMENTS
# ==========================================================

st.subheader(
    "💰 Market Segmentation"
)

try:

    response = requests.get(
        f"{API_BASE}/analytics/price-segments"
    )

    segment_data = response.json()

    df = pd.DataFrame({

        "Segment":
            list(segment_data.keys()),

        "Products":
            list(segment_data.values())
    })

    fig = px.pie(

        df,

        names="Segment",

        values="Products",

        title="Products by Price Segment"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

except:

    st.info(
        "Price segmentation data unavailable."
    )

# ==========================================================
# TOP BRANDS
# ==========================================================

st.subheader(
    "🏆 Top Brands"
)

try:

    response = requests.get(
        f"{API_BASE}/analytics/top-brands"
    )

    brands = response.json()

    if brands:

        df = pd.DataFrame(brands)

        fig = px.bar(

            df,

            x="brand",

            y="products",

            title="Top Brands by Product Count"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

except:

    st.info(
        "Brand analytics unavailable."
    )

# ==========================================================
# QUICK LINKS
# ==========================================================

st.divider()

st.subheader(
    "🚀 Quick Navigation"
)

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.info("📦 Products")

with c2:
    st.info("📈 Analytics")

with c3:
    st.info("💲 Price Trends")

with c4:
    st.info("📄 Reports")

# ==========================================================
# FOOTER
# ==========================================================

st.divider()

st.caption(
    "ShopSight AI | Enterprise Product Intelligence Platform"
)