import pyodbc

server = 'BHARAT\\SQLEXPRESS'
database = 'PetroleumDB'

connection_string = f'''
DRIVER={{ODBC Driver 17 for SQL Server}};
SERVER={server};
DATABASE={database};
Trusted_Connection=yes;
'''

conn = pyodbc.connect(connection_string)
cursor = conn.cursor()

merge_query = """
MERGE petroleum_silver AS target
USING (
    SELECT 
        TRY_CAST(trade_date AS DATE) AS trade_date,
        TRY_CAST(price AS DECIMAL(10,2)) AS price
    FROM petroleum_raw
    WHERE TRY_CAST(price AS DECIMAL(10,2)) IS NOT NULL
) AS source
ON target.trade_date = source.trade_date

WHEN MATCHED THEN
    UPDATE SET target.price = source.price

WHEN NOT MATCHED THEN
    INSERT (trade_date, price)
    VALUES (source.trade_date, source.price);
"""

try:
    cursor.execute(merge_query)
    conn.commit()
    print("Silver Load Successful!")

except Exception as e:
    print("Silver Load Failed!")
    print(e)

finally:
    conn.close()
