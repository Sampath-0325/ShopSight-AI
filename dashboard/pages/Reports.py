"""
Reports Dashboard
ShopSight AI
"""

import requests
import streamlit as st
from datetime import datetime

# ==========================================================
# PAGE CONFIG
# ==========================================================

st.set_page_config(
    page_title="Reports",
    page_icon="📄",
    layout="wide"
)

API_BASE = "http://localhost:8000/api"

# ==========================================================
# HEADER
# ==========================================================

st.title("📄 Executive Reporting Center")

st.caption(
    "Generate, Export and Download Business Reports"
)

# ==========================================================
# REPORT OVERVIEW
# ==========================================================

col1, col2, col3 = st.columns(3)

with col1:

    st.info(
        """
        ### 📊 CSV Reports

        Product Data

        Analytics Data

        Market Data
        """
    )

with col2:

    st.success(
        """
        ### 📈 Excel Reports

        Multi-Sheet Reports

        Analytics

        Executive Summary
        """
    )

with col3:

    st.warning(
        """
        ### 📄 PDF Reports

        Professional Layout

        Executive Dashboard

        Market Insights
        """
    )

st.divider()

# ==========================================================
# CSV EXPORTS
# ==========================================================

st.subheader(
    "📊 CSV Exports"
)

c1, c2 = st.columns(2)

with c1:

    st.link_button(
        "Download Products CSV",
        f"{API_BASE}/export/csv/products"
    )

with c2:

    st.link_button(
        "Download Analytics CSV",
        f"{API_BASE}/export/csv/analytics"
    )

# ==========================================================
# EXCEL EXPORTS
# ==========================================================

st.divider()

st.subheader(
    "📈 Excel Reports"
)

c1, c2 = st.columns(2)

with c1:

    st.link_button(
        "Products Excel",
        f"{API_BASE}/export/excel/products"
    )

with c2:

    st.link_button(
        "Executive Excel Report",
        f"{API_BASE}/export/excel/executive-report"
    )

# ==========================================================
# PDF REPORTS
# ==========================================================

st.divider()

st.subheader(
    "📄 PDF Reports"
)

c1, c2 = st.columns(2)

with c1:

    st.link_button(
        "Products PDF",
        f"{API_BASE}/export/pdf/products"
    )

with c2:

    st.link_button(
        "Executive PDF Report",
        f"{API_BASE}/export/pdf/executive-report"
    )

# ==========================================================
# REPORT GENERATOR
# ==========================================================

st.divider()

st.subheader(
    "⚙️ Report Generator"
)

report_type = st.selectbox(

    "Select Report Type",

    [

        "Executive Report",

        "Products Report",

        "Analytics Report",

        "Market Insights Report"
    ]
)

report_format = st.selectbox(

    "Select Format",

    [

        "PDF",

        "Excel",

        "CSV"
    ]
)

if st.button(
    "Generate Report",
    use_container_width=True
):

    st.success(

        f"{report_type} generated in "
        f"{report_format} format."
    )

# ==========================================================
# REPORT HISTORY
# ==========================================================

st.divider()

st.subheader(
    "🕒 Recent Reports"
)

report_history = [

    {
        "Report":
            "Executive Report",

        "Format":
            "PDF",

        "Generated":
            "Today"
    },

    {
        "Report":
            "Products Export",

        "Format":
            "Excel",

        "Generated":
            "Today"
    },

    {
        "Report":
            "Analytics Export",

        "Format":
            "CSV",

        "Generated":
            "Yesterday"
    }
]

st.dataframe(
    report_history,
    use_container_width=True
)

# ==========================================================
# REPORT STATISTICS
# ==========================================================

st.divider()

st.subheader(
    "📌 Reporting Metrics"
)

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(
        "Reports Generated",
        "128"
    )

with col2:

    st.metric(
        "PDF Reports",
        "42"
    )

with col3:

    st.metric(
        "Excel Reports",
        "58"
    )

with col4:

    st.metric(
        "CSV Reports",
        "28"
    )

# ==========================================================
# SCHEDULED REPORTS
# ==========================================================

st.divider()

st.subheader(
    "⏰ Scheduled Reports"
)

enable_schedule = st.toggle(
    "Enable Scheduled Reports"
)

if enable_schedule:

    frequency = st.selectbox(

        "Frequency",

        [

            "Daily",

            "Weekly",

            "Monthly"
        ]
    )

    st.success(
        f"Scheduled {frequency} reporting enabled."
    )

# ==========================================================
# SYSTEM STATUS
# ==========================================================

st.divider()

st.subheader(
    "🖥️ Export Service Status"
)

try:

    response = requests.get(
        f"{API_BASE}/export/status"
    )

    status = response.json()

    st.success(
        "Export Services Online"
    )

    st.json(status)

except:

    st.error(
        "Export Services Unavailable"
    )

# ==========================================================
# FOOTER
# ==========================================================

st.divider()

st.caption(
    f"""
    ShopSight AI Reporting Center
    Generated: {datetime.now()}
    """
)