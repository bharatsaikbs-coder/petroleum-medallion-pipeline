\# Petroleum Medallion Data Engineering Pipeline



\## Project Overview



This project implements a full Medallion Architecture (Bronze → Silver → Gold) data pipeline using Python, SQL Server, and FastAPI.



The pipeline simulates real-time crude oil price streaming and processes it through multiple data quality and transformation layers.



---



\## Architecture



Bronze Layer:

\- Raw crude oil price ingestion

\- Streaming simulation

\- Live scraping support

\- Stored in SQL Server



Silver Layer:

\- Data cleansing

\- Schema validation

\- Basic transformations

\- Business-ready structured data



Gold Layer:

\- Rolling averages (7-day MA)

\- Volatility calculations

\- Daily returns

\- Aggregated analytics-ready dataset



---



\## Tech Stack



\- Python

\- SQL Server

\- Pandas

\- PyODBC

\- FastAPI

\- Selenium

\- Git \& GitHub



---



\## Key Features



\- Real-time streaming simulation

\- Incremental processing (live processor)

\- REST API for data access

\- Medallion Architecture implementation

\- Automated transformation pipeline



---



\## How to Run



1\. Activate environment:

&nbsp;  conda activate petroleum



2\. Run streaming simulation:

&nbsp;  python simulate\_stream.py



3\. Run live silver processor:

&nbsp;  python silver\_live\_processor.py



4\. Run gold processor:

&nbsp;  python gold\_live\_processor.py



5\. Start API:

&nbsp;  uvicorn api:app --reload



---



\## API Endpoint



GET /wti/range?start=YYYY-MM-DD\&end=YYYY-MM-DD\&limit=10\&offset=0



---



\## Author


## Screenshots

### Swagger API
![Swagger](screenshots/swagger_api.png)

### Gold Table
![Gold](screenshots/gold_table.png)




Bharat Sai



