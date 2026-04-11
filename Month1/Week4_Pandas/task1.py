# 1.You are given a dataset sales.csv with columns:
# ['date', 'region', 'product', 'price', 'quantity', 'discount']

# 👉 Tasks:

# Convert date column to datetime
# Create a new column revenue = price * quantity * (1 - discount)
# Handle missing values:
# Fill missing discount with 0
# Drop rows where price or quantity is missing
# Find total revenue per region per month.

import pandas as pd

df=pd.read_csv('sales.csv')

df['date'] = pd.to_datetime(df['date'])
df['discount']=df['discount'].fillna(0)

df['revenue']=df['quantity']*df['price']*(1-df['discount'])

df=df.dropna(subset=['price','quantity'])

monthly_revenue=df.groupby(['region','month'])['revenue'].sum().reset_index()
