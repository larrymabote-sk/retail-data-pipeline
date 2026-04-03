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
product_summary = df.groupby("Product Category").agg(
    total_revenue=("Total_Amount", "sum"),
    total_quantity=("Quantity", "sum")
).reset_index().sort_values(by="total_revenue", ascending=False)

#Customer Summary
customer_summary = df.groupby("Customer ID").agg(
    total_spent=("Total_Amount", "sum"),
    total_orders=("Transaction ID", "count")
).reset_index().sort_values(by="total_spent", ascending=False)

# Revenue by gender
revenue_by_gender = df[df['is_valid']==True].groupby('Gender').agg(
    total_revenue=('Total Amount', 'sum'),
    total_transactions=('Transaction ID', 'count')
).reset_index()
revenue_by_gender.to_csv('gold/revenue_by_gender.csv', index=False)

# Revenue by age group
revenue_by_age = df[df['is_valid']==True].groupby('Age Group').agg(
    total_revenue=('Total Amount', 'sum'),
    total_transactions=('Transaction ID', 'count')
).reset_index()
revenue_by_age.to_csv('gold/revenue_by_age.csv', index=False)

# Revenue by age group and product category combined
revenue_age_category = df[df['is_valid']==True].groupby(['Age Group','Product Category']).agg(
    total_revenue=('Total Amount', 'sum')
).reset_index()
revenue_age_category.to_csv('gold/revenue_by_age_and_category.csv', index=False)

sales_summary.to_csv("gold/sales_summary.csv", index=False)
product_summary.to_csv("gold/product_summary.csv", index=False)
customer_summary.to_csv("gold/customer_summary.csv", index=False)

#Finding Top 10 Products
product_summary['is_top_product'] = product_summary['total_revenue'] > product_summary['total_revenue'].quantile(0.9)
product_summary['revenue_share'] = (
    product_summary['total_revenue'] / 
    product_summary['total_revenue'].sum() * 100
).round(2)

#Segmenting Customers
def segment(x):
    if x > 1000:
        return "High Value"
    elif x > 500:
        return "Medium Value"
    return "Low Value"

customer_summary["segment"] = customer_summary["total_spent"].apply(segment)
df.to_csv("data/gold/sales_summary.csv", index=False)
df.to_csv('data/gold/revenue_by_gender.csv', index=False)
df.to_csv('data/gold/revenue_by_age.csv', index=False)
df.to_csv('data/gold/revenue_by_age_and_category.csv', index=False) 

print(customer_summary.head())
print(product_summary.head())
print(sales_summary.head())
