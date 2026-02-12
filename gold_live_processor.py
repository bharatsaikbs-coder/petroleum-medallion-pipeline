import pyodbc
import time
import pandas as pd

connection_string = """
DRIVER={ODBC Driver 17 for SQL Server};
SERVER=BHARAT\\SQLEXPRESS;
DATABASE=PetroleumDB;
Trusted_Connection=yes;
"""

print("Starting Gold Live Processor...\n")

last_processed_id = 0

while True:
    try:
        conn = pyodbc.connect(connection_string)

        # Get new silver rows
        silver_query = """
        SELECT id, price, scraped_at
        FROM petroleum_silver_live
        WHERE id > ?
        ORDER BY id
        """

        silver_df = pd.read_sql(silver_query, conn, params=[last_processed_id])

        if not silver_df.empty:

            print(f"Processing {len(silver_df)} new rows...")

            for _, row in silver_df.iterrows():
                current_id = row["id"]

                # Fetch last 7 rows including current
                history_query = """
                SELECT TOP 7 id, price
                FROM petroleum_silver_live
                WHERE id <= ?
                ORDER BY id DESC
                """

                history_df = pd.read_sql(history_query, conn, params=[current_id])

                history_df = history_df.sort_values("id")

                # Calculate metrics
                ma_7 = history_df["price"].mean()

                if len(history_df) > 1:
                    daily_return = (
                        history_df["price"].iloc[-1] -
                        history_df["price"].iloc[-2]
                    ) / history_df["price"].iloc[-2]
                else:
                    daily_return = 0

                vol_7 = history_df["price"].pct_change().std()

                # Insert into Gold
                insert_query = """
                INSERT INTO petroleum_gold_live
                (id, price, scraped_at, ma_7, daily_return, vol_7)
                VALUES (?, ?, ?, ?, ?, ?)
                """

                cursor = conn.cursor()
                cursor.execute(insert_query,
                               int(row["id"]),
                               float(row["price"]),
                               row["scraped_at"],
                               float(ma_7),
                               float(daily_return),
                               float(vol_7) if not pd.isna(vol_7) else 0)

                conn.commit()

                last_processed_id = current_id

            print("Inserted into Gold.\n")

        conn.close()
        time.sleep(5)

    except Exception as e:
        print("Gold Processor Error:", e)
        time.sleep(5)
