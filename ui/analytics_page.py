import streamlit as st
from modules.analytics import (
    sales_by_category,
    sales_by_market,
    customer_segment
)


def show_analytics_page():

    if st.button("⬅ Back to Dashboard"):
        st.session_state.page = "dashboard"
        st.rerun()

    st.title("📊 Analytics Dashboard")

    if "dataset" not in st.session_state:
        st.warning("Please upload a dataset first.")
        return

    df = st.session_state.dataset

    # ==========================
    # DEBUG INFORMATION
    # ==========================

    st.subheader("🔍 Debug Information")

    st.write("Rows:", df.shape[0])
    st.write("Columns:", df.shape[1])

    st.write("### Column Names")
    st.write(df.columns.tolist())

    st.write("### Data Types")
    st.write(df.dtypes)

    st.write("### First 5 Rows")
    st.dataframe(df.head(), width="stretch")

    st.markdown("---")

    # ==========================
    # KPI CARDS
    # ==========================

    st.subheader("📌 Key Performance Indicators")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Rows", df.shape[0])

    with col2:
        st.metric("Columns", df.shape[1])

    with col3:
        st.metric("Missing Values", int(df.isnull().sum().sum()))

    with col4:
        st.metric("Duplicate Rows", int(df.duplicated().sum()))

    st.markdown("---")

    # ==========================
    # Check Required Columns
    # ==========================

    required_columns = [
        "sales",
        "category",
        "region",
        "segment"
    ]

    missing_columns = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing_columns:
        st.error(f"❌ Missing columns in dataset: {missing_columns}")
        return

    # ==========================
    # Charts
    # ==========================

    st.subheader("📊 Sales by Category")
    st.plotly_chart(
        sales_by_category(df),
        width="stretch"
    )

    st.subheader("🌍 Sales by Region")
    st.plotly_chart(
        sales_by_market(df),
        width="stretch"
    )

    st.subheader("🥧 Customer Segment")
    st.plotly_chart(
        customer_segment(df),
        width="stretch"
    )