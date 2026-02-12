import pandas as pd
import pyodbc

file_path = r"C:\petroleum_project\data\RWTCD.xls"

# Read raw data (skip metadata rows only)
df = pd.read_excel(file_path, sheet_name='Data 1', skiprows=2)

# Rename columns but DO NOT convert types
df.columns = ['trade_date', 'price']

# Convert everything to string (true raw behavior)
df['trade_date'] = df['trade_date'].astype(str)
df['price'] = df['price'].astype(str)

# SQL Connection
server = 'BHARAT\\SQLEXPRESS'
database = 'PetroleumDB'

connection_string = f'''
DRIVER={{ODBC Driver 17 for SQL Server}};
SERVER={server};
DATABASE={database};
Trusted_Connection=yes;
'''

try:
    conn = pyodbc.connect(connection_string)
    cursor = conn.cursor()

    insert_query = """
    INSERT INTO petroleum_raw (trade_date, price, source_file)
    VALUES (?, ?, ?)
    """

    data_to_insert = [
        (row.trade_date, row.price, "RWTCD.xls")
        for row in df.itertuples(index=False)
    ]

    cursor.fast_executemany = True
    cursor.executemany(insert_query, data_to_insert)

    conn.commit()
    print("Bronze Load Successful!")

except Exception as e:
    print("Bronze Load Failed!")
    print(e)

finally:
    conn.close()
