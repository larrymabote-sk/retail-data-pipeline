import pandas as pd
import os

df = pd.read_csv("silver/cleaned_sales_data.csv")
print(f"Loaded {len(df)} rows")

os.makedirs("gold", exist_ok=True)

df = df[df["is_valid"] == True]
df["Date"] = pd.to_datetime(df["Date"])
df["Total_Amount"] = df["Quantity"] * df["Price per Unit"]

sales_summary = df.groupby(df["Date"].dt.date).agg(
    total_revenue=("Total_Amount", "sum"),
    total_orders=("Transaction ID", "count"),
    total_quantity=("Quantity", "sum")
).reset_index()

print(sales_summary.head())

#Checking Product Performanve

product_summary = df.groupby("Product").agg(
    total_revenue=("Total_Amount", "sum"),
    total_quantity=("Quantity", "sum")
).reset_index().sort_values(by="total_revenue", ascending=False)