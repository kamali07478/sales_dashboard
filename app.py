import streamlit as st
import pandas as pd

st.set_page_config(page_title="Sales & Retail Trends Dashboard", layout="wide")

# Load and clean data
@st.cache_data
def load_data():
    df = pd.read_csv("superstore.csv", encoding="latin1")
    df = df.dropna(subset=["Order Date", "Sales", "Profit"])
    df["Order Date"] = pd.to_datetime(df["Order Date"])
    return df

df = load_data()

st.title("📊 Sales & Retail Trends Dashboard")
st.markdown("Explore sales, profit, and trends across categories and regions.")

# Show raw data preview
st.subheader("Dataset Preview")
st.dataframe(df.head(10))

st.write(f"Total records: {df.shape[0]}")

# Sidebar filters
st.sidebar.header("Filters")
regions = st.sidebar.multiselect("Select Region(s)", options=df["Region"].unique(), default=df["Region"].unique())
categories = st.sidebar.multiselect("Select Category(s)", options=df["Category"].unique(), default=df["Category"].unique())

# Apply filters
filtered_df = df[(df["Region"].isin(regions)) & (df["Category"].isin(categories))]

# Key metrics
col1, col2, col3 = st.columns(3)
col1.metric("Total Sales", f"${filtered_df['Sales'].sum():,.0f}")
col2.metric("Total Profit", f"${filtered_df['Profit'].sum():,.0f}")
col3.metric("Total Orders", f"{filtered_df['Order ID'].nunique():,}")

# Sales by category chart
st.subheader("Sales by Category")
category_sales = filtered_df.groupby("Category")["Sales"].sum().sort_values(ascending=False)
st.bar_chart(category_sales)

# Sales by region chart
st.subheader("Sales by Region")
region_sales = filtered_df.groupby("Region")["Sales"].sum().sort_values(ascending=False)
st.bar_chart(region_sales)

# Monthly sales trend
st.subheader("Monthly Sales Trend")
filtered_df["Month"] = filtered_df["Order Date"].dt.to_period("M").astype(str)
monthly_trend = filtered_df.groupby("Month")["Sales"].sum()
st.line_chart(monthly_trend)
# Key insights summary
st.subheader("📌 Key Insights")
st.markdown("""
- **Technology** is the top-performing category in both sales and profit.
- **Furniture** generates high sales but the lowest profit — likely due to heavy discounting.
- **West** is the most profitable region; **Central** has strong sales but weaker profit margins.
- Sales show a clear seasonal spike around **September and November**, likely tied to back-to-school and holiday shopping.
""")