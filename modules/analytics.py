import plotly.express as px


def sales_by_category(df):

    category_sales = df.groupby("category", as_index=False)["sales"].sum()

    fig = px.bar(
        category_sales,
        x="category",
        y="sales",
        color="category",
        title="Sales by Category"
    )

    fig.update_layout(
        xaxis_title="Category",
        yaxis_title="Total Sales"
    )

    return fig


def sales_by_market(df):

    region_sales = df.groupby("region", as_index=False)["sales"].sum()

    fig = px.bar(
        region_sales,
        x="region",
        y="sales",
        color="region",
        title="Sales by Region"
    )

    fig.update_layout(
        xaxis_title="Region",
        yaxis_title="Total Sales"
    )

    return fig


def customer_segment(df):

    segment_sales = df.groupby("segment", as_index=False)["sales"].sum()

    fig = px.pie(
        segment_sales,
        names="segment",
        values="sales",
        hole=0.4,
        title="Customer Segment"
    )

    return fig