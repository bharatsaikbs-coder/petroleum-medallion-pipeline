import pandas as pd
import pyodbc
import time
from datetime import datetime

# ============================
# SQL CONNECTION
# ============================

connection_string = """
DRIVER={ODBC Driver 17 for SQL Server};
SERVER=BHARAT\\SQLEXPRESS;
DATABASE=PetroleumDB;
Trusted_Connection=yes;
"""

# ============================
# LOAD HISTORICAL DATA
# ============================

file_path = "data\\RWTCd.xls"

df = pd.read_excel(file_path, sheet_name="Data 1")

# Clean data
df = df.iloc[2:]
df.columns = ["trade_date", "price"]
df["price"] = pd.to_numeric(df["price"], errors="coerce")
df = df.dropna()

print("Total rows loaded:", len(df))
print("Starting streaming simulation...\n")

# ============================
# STREAM SIMULATION
# ============================

conn = pyodbc.connect(connection_string)
cursor = conn.cursor()

for index, row in df.iterrows():
    price = float(row["price"])
    timestamp = datetime.now()

    cursor.execute("""
        INSERT INTO petroleum_bronze_live (price, scraped_at)
        VALUES (?, ?)
    """, price, timestamp)

    conn.commit()

    print(f"Inserted price {price} at {timestamp}")

    time.sleep(2)

conn.close()
