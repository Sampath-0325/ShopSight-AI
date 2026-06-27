"""
Price Trends Dashboard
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
    page_title="Price Trends",
    page_icon="📈",
    layout="wide"
)

API_BASE = "http://localhost:8000/api"

st.title("📈 Price Intelligence Center")
st.caption(
    "Historical Trends, Volatility & Price Analytics"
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
# LOAD PRODUCTS
# ==========================================================

products_response = requests.get(
    f"{API_BASE}/products?limit=1000"
).json()

products = products_response.get(
    "products",
    []
)

if not products:

    st.warning(
        "No products available."
    )

    st.stop()

# ==========================================================
# PRODUCT SELECTOR
# ==========================================================

product_map = {

    product["name"]:
    product["id"]

    for product in products
}

selected_product = st.sidebar.selectbox(

    "Select Product",

    list(product_map.keys())
)

product_id = product_map[
    selected_product
]

# ==========================================================
# PRICE HISTORY
# ==========================================================

history = fetch(
    f"/analytics/price-trend/{product_id}"
)

dates = history.get(
    "dates",
    []
)

prices = history.get(
    "prices",
    []
)

# ==========================================================
# PRICE TREND CHART
# ==========================================================

st.subheader(
    "📊 Historical Price Trend"
)

if prices:

    trend_df = pd.DataFrame({

        "Date": dates,

        "Price": prices
    })

    fig = px.line(

        trend_df,

        x="Date",

        y="Price",

        markers=True,

        title="Price Trend Analysis"
    )

    st.plotly_chart(

        fig,

        use_container_width=True
    )

else:

    st.info(
        "No historical data available."
    )

# ==========================================================
# KPI METRICS
# ==========================================================

st.divider()

st.subheader(
    "📌 Price Statistics"
)

if prices:

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric(
            "Current Price",
            round(
                prices[-1],
                2
            )
        )

    with col2:

        st.metric(
            "Lowest Price",
            round(
                min(prices),
                2
            )
        )

    with col3:

        st.metric(
            "Highest Price",
            round(
                max(prices),
                2
            )
        )

    with col4:

        avg_price = (
            sum(prices)
            /
            len(prices)
        )

        st.metric(
            "Average Price",
            round(
                avg_price,
                2
            )
        )

# ==========================================================
# MOVING AVERAGE
# ==========================================================

st.divider()

st.subheader(
    "📉 Moving Average"
)

if len(prices) >= 5:

    moving_avg = []

    for i in range(

        len(prices) - 4

    ):

        moving_avg.append(

            round(

                sum(
                    prices[i:i+5]
                ) / 5,

                2
            )
        )

    ma_df = pd.DataFrame({

        "Date":

            dates[4:],

        "Moving Average":

            moving_avg
    })

    fig = px.line(

        ma_df,

        x="Date",

        y="Moving Average",

        title="5 Point Moving Average"
    )

    st.plotly_chart(

        fig,

        use_container_width=True
    )

# ==========================================================
# PRICE CHANGE TABLE
# ==========================================================

st.divider()

st.subheader(
    "📋 Historical Records"
)

history_records = fetch(
    f"/analytics/price-history/{product_id}"
)

records = history_records.get(
    "records",
    []
)

if records:

    table_data = []

    for record in records:

        table_data.append({

            "Old Price":
                record["old_price"],

            "New Price":
                record["new_price"],

            "Difference":
                record[
                    "price_difference"
                ],

            "% Change":
                record[
                    "percentage_change"
                ],

            "Date":
                record[
                    "detected_at"
                ]
        })

    history_df = pd.DataFrame(
        table_data
    )

    st.dataframe(

        history_df,

        use_container_width=True,

        height=300
    )

# ==========================================================
# TOP PRICE DROPS
# ==========================================================

st.divider()

st.subheader(
    "🔥 Top Price Drops"
)

drops = fetch(
    "/analytics/top-price-drops"
)

if drops:

    drop_rows = []

    for item in drops:

        drop_rows.append({

            "Product ID":
                item["product_id"],

            "Old Price":
                item["old_price"],

            "New Price":
                item["new_price"],

            "% Change":
                item[
                    "percentage_change"
                ]
        })

    drop_df = pd.DataFrame(
        drop_rows
    )

    st.dataframe(

        drop_df,

        use_container_width=True
    )

# ==========================================================
# VOLATILITY ANALYSIS
# ==========================================================

st.divider()

st.subheader(
    "⚡ Price Volatility"
)

if len(prices) > 1:

    volatility = (

        max(prices)

        -

        min(prices)
    )

    st.metric(

        "Price Volatility",

        round(
            volatility,
            2
        )
    )

    gauge = go.Figure(

        go.Indicator(

            mode="gauge+number",

            value=volatility,

            title={
                "text":
                "Volatility Score"
            },

            gauge={

                "axis": {
                    "range": [
                        0,
                        max(
                            volatility * 2,
                            1
                        )
                    ]
                }
            }
        )
    )

    st.plotly_chart(

        gauge,

        use_container_width=True
    )

# ==========================================================
# FOOTER
# ==========================================================

st.divider()

st.caption(
    "ShopSight AI | Price Intelligence Layer"
)