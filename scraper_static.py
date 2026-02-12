import requests
from bs4 import BeautifulSoup
import pyodbc
from datetime import datetime

URL = "https://www.marketwatch.com/investing/future/cl.1"

server = 'BHARAT\\SQLEXPRESS'
database = 'PetroleumDB'

connection_string = f'''
DRIVER={{ODBC Driver 17 for SQL Server}};
SERVER={server};
DATABASE={database};
Trusted_Connection=yes;
'''

def validate_price(price):
    try:
        price = float(price)
        if price <= 0 or price > 500:
            raise ValueError("Price out of realistic range")
        return price
    except:
        raise ValueError("Invalid price format")

try:
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                      "AppleWebKit/537.36 (KHTML, like Gecko) "
                      "Chrome/120.0.0.0 Safari/537.36"
    }

    response = requests.get(URL, headers=headers, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    price_element = soup.find("bg-quote", {"class": "value"})

    if not price_element:
        raise Exception("Price element not found — possible layout change")

    raw_price = price_element.text.strip()
    price = validate_price(raw_price)

    trade_date = datetime.now().date()

    conn = pyodbc.connect(connection_string)
    cursor = conn.cursor()

    insert_query = """
    INSERT INTO petroleum_raw (trade_date, price, source_file)
    VALUES (?, ?, ?)
    """

    cursor.execute(insert_query, str(trade_date), str(price), "marketwatch_scrape")
    conn.commit()
    conn.close()

    print("Scrape and Bronze insert successful!")

except Exception as e:
    print("Scraper failed!")
    print(e)
