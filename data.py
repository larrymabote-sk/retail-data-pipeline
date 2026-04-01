import pandas as pd
import numpy as np

df = pd.read_csv("retail_sales_dataset.csv")
print(df.head(20))
print(df.columns.to_list)
print(df.shape)
print(df.dtypes)

print(df['Date'].nunique())
print(df['Date'].min())
print(df['Date'].max())