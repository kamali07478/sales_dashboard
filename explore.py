import pandas as pd

# Load the dataset
df = pd.read_csv("superstore.csv", encoding="latin1")

# Drop rows that are completely empty in key columns
df = df.dropna(subset=["Order Date", "Sales", "Profit"])

# Convert Order Date to actual date format
df["Order Date"] = pd.to_datetime(df["Order Date"])

# Confirm the cleanup worked
print(df.shape)
print(df.info())
print(df.head())
print(df.shape)
print(df["Order Date"].dtype)
# Total sales by category
sales_by_category = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)
print("\nTotal Sales by Category:")
print(sales_by_category)

# Total profit by category
profit_by_category = df.groupby("Category")["Profit"].sum().sort_values(ascending=False)
print("\nTotal Profit by Category:")
print(profit_by_category)
# Sales and profit by region
region_summary = df.groupby("Region")[["Sales", "Profit"]].sum().sort_values("Sales", ascending=False)
print("\nSales & Profit by Region:")
print(region_summary)

# Monthly sales trend
df["Month"] = df["Order Date"].dt.to_period("M")
monthly_sales = df.groupby("Month")["Sales"].sum()
print("\nMonthly Sales Trend (first 12 months):")
print(monthly_sales.head(12))