import streamlit as st
from modules.data_cleaning import clean_data


def show_data_cleaning_page():

    if st.button("⬅ Back to Dashboard"):
        st.session_state.page = "dashboard"
        st.rerun()

    st.title("🧹 Data Cleaning")

    if "dataset" not in st.session_state:
        st.warning("Please upload a dataset first.")
        return

    df = st.session_state.dataset

    st.subheader("📄 Original Dataset")
    st.dataframe(df, width="stretch")

    st.markdown("---")

    if st.button("🧹 Clean Dataset"):

        cleaned_df = clean_data(df)

        st.session_state.cleaned_dataset = cleaned_df

        st.success("✅ Dataset Cleaned Successfully!")

        st.subheader("📄 Cleaned Dataset")
        st.dataframe(cleaned_df, width="stretch")

        st.subheader("📊 Cleaning Summary")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Original Rows", df.shape[0])

        with col2:
            st.metric("Cleaned Rows", cleaned_df.shape[0])

        st.metric(
            "Duplicates Removed",
            df.duplicated().sum()
        )