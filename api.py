from fastapi import FastAPI
import pyodbc
from datetime import date

app = FastAPI()

server = 'BHARAT\\SQLEXPRESS'
database = 'PetroleumDB'

connection_string = f'''
DRIVER={{ODBC Driver 17 for SQL Server}};
SERVER={server};
DATABASE={database};
Trusted_Connection=yes;
'''

def get_connection():
    return pyodbc.connect(connection_string)


@app.get("/wti/range")
def get_range(start: str, end: str, limit: int = 100, offset: int = 0):

    query = """
        SELECT trade_date, price, ma_7, daily_return, vol_30
        FROM petroleum_gold
        WHERE trade_date BETWEEN ? AND ?
        ORDER BY trade_date
        OFFSET ? ROWS
        FETCH NEXT ? ROWS ONLY
    """

    conn = pyodbc.connect(connection_string)
    cursor = conn.cursor()
    cursor.execute(query, start, end, offset, limit)

    rows = cursor.fetchall()
    columns = [column[0] for column in cursor.description]

    conn.close()

    return [dict(zip(columns, row)) for row in rows]
