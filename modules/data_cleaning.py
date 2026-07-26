import pandas as pd


def clean_data(df):

    cleaned_df = df.copy()

    # Remove duplicate rows
    cleaned_df = cleaned_df.drop_duplicates()

    # Remove rows where all values are missing
    cleaned_df = cleaned_df.dropna(how="all")

    # Fill missing values
    for column in cleaned_df.columns:

        # Check if column is numeric
        if pd.api.types.is_numeric_dtype(cleaned_df[column]):

            cleaned_df[column] = cleaned_df[column].fillna(
                cleaned_df[column].median()
            )

        else:
            cleaned_df[column] = cleaned_df[column].fillna("Unknown")

    return cleaned_df