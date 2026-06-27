"""
Products Dashboard
ShopSight AI
"""

import requests
import pandas as pd
import streamlit as st

# ==========================================================
# PAGE CONFIG
# ==========================================================

st.set_page_config(
    page_title="Products",
    page_icon="📦",
    layout="wide"
)

API_BASE = "http://localhost:8000/api"

st.title("📦 Product Intelligence Center")
st.caption(
    "Search, Filter and Analyze Products"
)

# ==========================================================
# LOAD PRODUCTS
# ==========================================================

@st.cache_data(ttl=60)
def load_products():

    try:

        response = requests.get(
            f"{API_BASE}/products?limit=1000"
        )

        data = response.json()

        return data.get(
            "products",
            []
        )

    except:

        return []

# ==========================================================
# FETCH DATA
# ==========================================================

products = load_products()

if not products:

    st.warning(
        "No products found."
    )

    st.stop()

df = pd.DataFrame(products)

# ==========================================================
# SIDEBAR FILTERS
# ==========================================================

st.sidebar.header(
    "🔍 Filters"
)

# Search
search = st.sidebar.text_input(
    "Search Product"
)

# Category
categories = ["All"]

if "category" in df.columns:

    categories.extend(
        sorted(
            df["category"]
            .dropna()
            .unique()
            .tolist()
        )
    )

selected_category = (
    st.sidebar.selectbox(
        "Category",
        categories
    )
)

# Rating
min_rating = (
    st.sidebar.slider(
        "Minimum Rating",
        0.0,
        5.0,
        0.0,
        0.1
    )
)

# Price
price_min = int(
    df["current_price"].min()
)

price_max = int(
    df["current_price"].max()
)

selected_price = (
    st.sidebar.slider(

        "Price Range",

        price_min,

        price_max,

        (
            price_min,
            price_max
        )
    )
)

# ==========================================================
# FILTER LOGIC
# ==========================================================

filtered_df = df.copy()

if search:

    filtered_df = filtered_df[
        filtered_df["name"]
        .str.contains(
            search,
            case=False,
            na=False
        )
    ]

if selected_category != "All":

    filtered_df = filtered_df[
        filtered_df["category"]
        ==
        selected_category
    ]

filtered_df = filtered_df[
    filtered_df["rating"]
    >= min_rating
]

filtered_df = filtered_df[

    (
        filtered_df["current_price"]
        >= selected_price[0]
    )

    &

    (
        filtered_df["current_price"]
        <= selected_price[1]
    )
]

# ==========================================================
# KPI CARDS
# ==========================================================

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(
        "Products",
        len(filtered_df)
    )

with col2:

    st.metric(
        "Avg Price",
        round(
            filtered_df[
                "current_price"
            ].mean(),
            2
        )
    )

with col3:

    st.metric(
        "Avg Rating",
        round(
            filtered_df[
                "rating"
            ].mean(),
            2
        )
    )

with col4:

    st.metric(
        "Avg Discount",
        round(
            filtered_df[
                "discount_percentage"
            ].mean(),
            2
        )
    )

st.divider()

# ==========================================================
# PRODUCT TABLE
# ==========================================================

st.subheader(
    "📋 Product Dataset"
)

display_columns = [

    "name",

    "category",

    "current_price",

    "rating",

    "review_count",

    "discount_percentage",

    "source_website"
]

available_columns = [

    col for col in display_columns

    if col in filtered_df.columns
]

st.dataframe(

    filtered_df[
        available_columns
    ],

    use_container_width=True,

    height=500
)

# ==========================================================
# PRODUCT CARDS
# ==========================================================

st.divider()

st.subheader(
    "🛍️ Product Highlights"
)

top_products = (

    filtered_df

    .sort_values(

        by="rating",

        ascending=False
    )

    .head(6)
)

cols = st.columns(3)

for index, row in enumerate(
    top_products.iterrows()
):

    _, product = row

    with cols[index % 3]:

        st.container()

        st.markdown(
            f"""
            ### {product['name'][:40]}

            ⭐ Rating:
            {product['rating']}

            💰 Price:
            {product['current_price']}

            🎯 Discount:
            {product['discount_percentage']}%
            """
        )

# ==========================================================
# EXPORTS
# ==========================================================

st.divider()

st.subheader(
    "📤 Quick Exports"
)

col1, col2, col3 = st.columns(3)

with col1:

    st.link_button(

        "CSV Export",

        f"{API_BASE}/export/csv/products"
    )

with col2:

    st.link_button(

        "Excel Export",

        f"{API_BASE}/export/excel/products"
    )

with col3:

    st.link_button(

        "PDF Report",

        f"{API_BASE}/export/pdf/products"
    )

# ==========================================================
# DATA SUMMARY
# ==========================================================

st.divider()

st.subheader(
    "📊 Dataset Summary"
)

st.write(

    filtered_df.describe(
        include="all"
    )
)