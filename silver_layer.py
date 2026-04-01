import pandas as pd
import os

# Load from Bronze - always read from the bronze layer
df = pd.read_csv('bronze/raw_sales_data.csv')

print(f" Loaded {len(df)} rows from Bronze layer")

# Create silver folder
os.makedirs('silver', exist_ok=True)

missing_before = df.isnull().sum()

df['Date'] = pd.to_datetime(df['Date'], errors = 'coerce')
print(df.isnull().sum())
print(df.isnull().sum() / len(df) * 100)

print(f"Total rows: {len(df)}")
print(f"Unique Transaction IDs: {df['Transaction ID'].nunique()}")
print(f"Duplicates: {df.duplicated(subset=['Transaction ID']).sum()}")

#For Time-based Analysis
df['Month'] = df['Date'].dt.month
df['Year'] = df['Date'].dt.year
df['Quarter'] = df['Date'].dt.quarter
df['Day of Week'] = df['Date'].dt.strftime('%A')
df['Month Name'] = df['Date'].dt.strftime('%B')

#For Customer Segmentation
df['Age Group'] = pd.cut(
    df['Age'],
    bins = [0,18,25,35,45,60,100], 
    labels=['Under 18', '18-25', '26-35', '36-45', '46-60', '60+']
)

#For Revenue Analysis
df['is_valid'] = True
df['invalid_reason'] = None

# Quantity must be positive
df.loc[df['Quantity'] <= 0, 'is_valid'] = False
df.loc[df['Quantity'] <= 0, 'invalid_reason'] = 'Invalid quantity'

# Price must be positive
df.loc[df['Price per Unit'] <= 0, 'is_valid'] = False
df.loc[df['Price per Unit'] <= 0, 'invalid_reason'] = 'Invalid price'

# Total Amount must match Quantity x Price per Unit
df['expected_total'] = df['Quantity'] * df['Price per Unit']
df['amount_mismatch'] = abs(df['Total Amount'] - df['expected_total']) > 0.01
df.loc[df['amount_mismatch'], 'is_valid'] = False
df.loc[df['amount_mismatch'], 'invalid_reason'] = 'Total amount mismatch'

# Drop helper columns
df = df.drop(columns=['expected_total', 'amount_mismatch'])

print(df.head(20))

#Saving file
print("Saving file...")
df.to_csv("silver/cleaned_sales_data.csv", index=False)
print("Saved successfully!")