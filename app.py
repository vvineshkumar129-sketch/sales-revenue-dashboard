import streamlit as st
import pandas as pd
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="Sales & Revenue Dashboard",
    page_icon="📊",
    layout="wide"
)

# Title
st.title("📊 Sales & Revenue Analysis Dashboard")
st.markdown("Analyze sales performance, revenue trends, and top products.")

# File Upload
uploaded_file = st.file_uploader(
    "Upload a CSV or Excel file",
    type=["csv", "xlsx"]
)

# Load Data
if uploaded_file is not None:
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)
else:
    df = pd.read_csv("data/sales_data.csv")

# Convert Date column
df["Date"] = pd.to_datetime(df["Date"])

# Sidebar Filters
st.sidebar.header("Filters")

category_filter = st.sidebar.multiselect(
    "Select Category",
    options=df["Category"].unique(),
    default=df["Category"].unique()
)

product_filter = st.sidebar.multiselect(
    "Select Product",
    options=df["Product"].unique(),
    default=df["Product"].unique()
)

# Filter data
filtered_df = df[
    (df["Category"].isin(category_filter)) &
    (df["Product"].isin(product_filter))
]

# KPI Calculations
total_revenue = filtered_df["Revenue"].sum()
total_quantity = filtered_df["Quantity"].sum()
total_products = filtered_df["Product"].nunique()

# KPI Cards
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("💰 Total Revenue", f"₹{total_revenue:,.0f}")

with col2:
    st.metric("📦 Units Sold", f"{total_quantity:,}")

with col3:
    st.metric("🛒 Products", total_products)

st.divider()

# Revenue Trend
revenue_trend = (
    filtered_df.groupby("Date")["Revenue"]
    .sum()
    .reset_index()
)

fig_line = px.line(
    revenue_trend,
    x="Date",
    y="Revenue",
    title="Revenue Trend Over Time",
    markers=True
)

st.plotly_chart(fig_line, use_container_width=True)

# Top Products
top_products = (
    filtered_df.groupby("Product")["Revenue"]
    .sum()
    .reset_index()
    .sort_values("Revenue", ascending=False)
)

fig_bar = px.bar(
    top_products,
    x="Product",
    y="Revenue",
    title="Top Performing Products",
    text_auto=True
)

st.plotly_chart(fig_bar, use_container_width=True)

# Revenue by Category
category_sales = (
    filtered_df.groupby("Category")["Revenue"]
    .sum()
    .reset_index()
)

fig_pie = px.pie(
    category_sales,
    names="Category",
    values="Revenue",
    title="Revenue Distribution by Category"
)

st.plotly_chart(fig_pie, use_container_width=True)

# Data Table
st.subheader("📋 Sales Data")

st.dataframe(
    filtered_df,
    use_container_width=True
)