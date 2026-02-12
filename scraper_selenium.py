import time
from datetime import datetime
import pyodbc

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager


connection_string = """
DRIVER={ODBC Driver 17 for SQL Server};
SERVER=BHARAT\\SQLEXPRESS;
DATABASE=PetroleumDB;
Trusted_Connection=yes;
"""


chrome_options = Options()
chrome_options.add_argument("--headless=new")
chrome_options.add_argument("--disable-gpu")
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-dev-shm-usage")
chrome_options.add_argument("--window-size=1920,1080")


while True:
    driver = None
    try:
        print("Starting Chrome...")

        driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=chrome_options
        )

        driver.set_page_load_timeout(30)
        driver.get("https://finance.yahoo.com/quote/CL=F")

        wait = WebDriverWait(driver, 20)

        # 🔥 WAIT UNTIL TEXT IS NOT EMPTY
        wait.until(lambda d: d.find_element(
            By.XPATH,
            '//fin-streamer[@data-field="regularMarketPrice"]'
        ).text.strip() != "")

        price_element = driver.find_element(
            By.XPATH,
            '//fin-streamer[@data-field="regularMarketPrice"]'
        )

        price_text = price_element.text.strip()

        print("Raw scraped text:", repr(price_text))

        price = float(price_text.replace(",", ""))

        timestamp = datetime.now()

        print(f"Scraped price: {price} at {timestamp}")

        conn = pyodbc.connect(connection_string)
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO petroleum_bronze_live (price, scraped_at)
            VALUES (?, ?)
        """, price, timestamp)

        conn.commit()
        conn.close()

        print("Inserted into petroleum_bronze_live")
        print("Sleeping 60 seconds...\n")

        driver.quit()
        time.sleep(60)

    except Exception as e:
        print("Scraper failed:", e)

        if driver:
            try:
                driver.quit()
            except:
                pass

        print("Retrying in 60 seconds...\n")
        time.sleep(60)
