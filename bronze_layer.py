import pandas as pd
import os

# Load raw data
df = pd.read_csv('retail_sales_dataset.csv')

# Create bronze folder if it doesn't exist
os.makedirs('bronze', exist_ok=True)

# Save raw data exactly as it came - no changes whatsoever
df.to_csv('bronze/raw_sales_data.csv', index=False)

print(f"✅ Bronze layer complete")
print(f"   Rows saved : {len(df)}")
print(f"   Columns    : {len(df.columns)}")
print(f"   File saved : bronze/raw_sales_data.csv")