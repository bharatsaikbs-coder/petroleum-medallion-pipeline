import pandas as pd

file_path = r"C:\petroleum_project\data\RWTCD.xls"

# Skip first TWO rows
df = pd.read_excel(file_path, sheet_name='Data 1', skiprows=2)

# Rename columns properly
df.columns = ['trade_date', 'price']

# Convert data types
df['trade_date'] = pd.to_datetime(df['trade_date'])
df['price'] = pd.to_numeric(df['price'], errors='coerce')

print("Cleaned Preview:")
print(df.head())

print("\nData Types:")
print(df.dtypes)

print("\nTotal Records:", len(df))
