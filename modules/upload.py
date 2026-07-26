import pandas as pd
import streamlit as st


def upload_dataset():

    uploaded_file = st.file_uploader(
        "Upload CSV or Excel File",
        type=["csv", "xlsx"]
    )

    if uploaded_file is None:
        return None

    try:

        if uploaded_file.name.endswith(".csv"):

            # Try normal comma-separated CSV
            try:
                df = pd.read_csv(uploaded_file)

            except Exception:
                uploaded_file.seek(0)

                # Try semicolon-separated CSV
                try:
                    df = pd.read_csv(uploaded_file, sep=";")

                except Exception:
                    uploaded_file.seek(0)

                    # Auto-detect separator
                    df = pd.read_csv(
                        uploaded_file,
                        sep=None,
                        engine="python"
                    )

        else:
            df = pd.read_excel(uploaded_file)

        # Clean column names
        df.columns = (
            df.columns
            .str.strip()
            .str.lower()
            .str.replace(" ", "_")
        )

        return df

    except Exception as e:
        st.error(f"Error reading file: {e}")
        return None