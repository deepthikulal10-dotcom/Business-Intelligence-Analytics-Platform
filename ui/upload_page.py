import streamlit as st
from modules.upload import upload_dataset


def show_upload_page():

    if st.button("⬅ Back to Dashboard"):
        st.session_state.page = "dashboard"
        st.rerun()

    st.title("📂 Upload Dataset")

    df = upload_dataset()

    # Stop here if no file is uploaded
    if df is None:
        return

    # -----------------------------
    # DEBUG
    # -----------------------------
    st.subheader("🔍 Debug Information")
    st.write("Shape after upload:", df.shape)

    st.write("### First 5 Rows")
    st.dataframe(df.head(), use_container_width=True)

    # Save dataset
    st.session_state.dataset = df

    st.success("✅ Dataset Uploaded Successfully!")

    # -----------------------------
    # Dataset Preview
    # -----------------------------
    st.subheader("📄 Dataset Preview")
    st.dataframe(df, use_container_width=True)

    # -----------------------------
    # Dataset Information
    # -----------------------------
    st.subheader("📋 Dataset Information")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Rows", df.shape[0])

    with col2:
        st.metric("Columns", df.shape[1])

    # -----------------------------
    # Column Names
    # -----------------------------
    st.subheader("📝 Column Names")
    st.write(df.columns.tolist())

    # -----------------------------
    # Data Types
    # -----------------------------
    st.subheader("🔠 Data Types")

    datatype_df = (
        df.dtypes.astype(str)
        .reset_index()
        .rename(columns={
            "index": "Column",
            0: "Data Type"
        })
    )

    st.dataframe(datatype_df, use_container_width=True)

    # -----------------------------
    # Missing Values
    # -----------------------------
    st.subheader("❗ Missing Values")

    missing = df.isnull().sum().reset_index()
    missing.columns = ["Column", "Missing Values"]

    st.dataframe(missing, use_container_width=True)

    # -----------------------------
    # Duplicate Rows
    # -----------------------------
    st.subheader("📄 Duplicate Rows")

    st.metric(
        "Duplicate Rows",
        int(df.duplicated().sum())
    )

    # -----------------------------
    # Statistical Summary
    # -----------------------------
    st.subheader("📈 Statistical Summary")

    try:
        summary = df.describe(include="all").fillna("")
        st.dataframe(summary, use_container_width=True)

    except Exception as e:
        st.error(f"Error generating summary: {e}")