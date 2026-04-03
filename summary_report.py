import pandas as pd

sales = pd.read_csv('gold/sales_summary.csv')
products = pd.read_csv('gold/product_summary.csv')
gender = pd.read_csv('gold/revenue_by_gender.csv')
age = pd.read_csv('gold/revenue_by_age.csv')

print("=" * 50)
print("RETAILFLOW — BUSINESS INSIGHTS SUMMARY")
print("=" * 50)

print(f"\n SALES OVERVIEW")
print(f"   Total Revenue    : {sales['total_revenue'].sum():,.2f} MZN")
print(f"   Total Orders     : {sales['total_orders'].sum():,}")
print(f"   Total Quantity   : {sales['total_quantity'].sum():,}")

print(f"\n TOP PRODUCT CATEGORY")
top = products.loc[products['total_revenue'].idxmax()]
print(f"   {top['Product Category']} — {top['total_revenue']:,.2f} MZN")

print(f"\n REVENUE BY GENDER")
for _, row in gender.iterrows():
    print(f"   {row['Gender']} — {row['total_revenue']:,.2f} MZN")

print(f"\n REVENUE BY AGE GROUP")
age_sorted = age.sort_values('total_revenue', ascending=False)
for _, row in age_sorted.iterrows():
    print(f"   {row['Age Group']} — {row['total_revenue']:,.2f} MZN")

print("\n" + "=" * 50)