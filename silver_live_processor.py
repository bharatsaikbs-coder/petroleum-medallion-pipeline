import pyodbc
import time

connection_string = """
DRIVER={ODBC Driver 17 for SQL Server};
SERVER=BHARAT\\SQLEXPRESS;
DATABASE=PetroleumDB;
Trusted_Connection=yes;
"""

print("Starting Silver Live Processor...\n")

last_processed_id = 0

while True:
    try:
        conn = pyodbc.connect(connection_string)
        cursor = conn.cursor()

        cursor.execute("""
            SELECT id, price, scraped_at
            FROM petroleum_bronze_live
            WHERE id > ?
            ORDER BY id
        """, last_processed_id)

        rows = cursor.fetchall()

        if rows:
            print(f"Processing {len(rows)} new rows...")

            for row in rows:
                bronze_id = row[0]
                price = row[1]
                scraped_at = row[2]

                cursor.execute("""
                    INSERT INTO petroleum_silver_live (id, price, scraped_at)
                    VALUES (?, ?, ?)
                """, bronze_id, price, scraped_at)

                last_processed_id = bronze_id

            conn.commit()
            print("Inserted into Silver.\n")

        conn.close()

        time.sleep(5)

    except Exception as e:
        print("Silver Processor Error:", e)
        time.sleep(5)
