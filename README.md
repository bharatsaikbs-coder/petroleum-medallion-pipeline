📌 Project Overview

This project demonstrates a real-world Medallion Architecture (Bronze → Silver → Gold) data engineering pipeline built using Python, SQL Server, and FastAPI.

The pipeline processes crude oil (WTI) price data and transforms it across multiple layers:

Bronze Layer – Raw ingestion

Silver Layer – Cleaned & structured data

Gold Layer – Aggregated analytics-ready dataset

FastAPI – Exposes Gold data via REST API

🏗 Architecture

Bronze → Silver → Gold → FastAPI → Swagger UI

⚙️ Tech Stack

Python

SQL Server

FastAPI

Pandas

Uvicorn

Git & GitHub

🔄 Pipeline Flow
🥉 Bronze Layer

Loads raw crude oil data

Stores without transformations

🥈 Silver Layer

Cleans null values

Standardizes date formats

Adds structured schema

🥇 Gold Layer

Calculates rolling averages

Aggregates insights

Optimized for analytics queries

API Endpoint
GET /wti/range?start=YYYY-MM-DD&end=YYYY-MM-DD

Swagger UI:
http://127.0.0.1:8000/docs

🚀 How to Run
uvicorn api:app --reload

🎯 Key Concepts Demonstrated

Medallion Architecture

ETL Pipeline Design

SQL Transformations

Streaming Simulation

REST API Integration

Production-style Data Modeling

👨‍💻 Author

Bharath Sai
Data Engineer | Python | SQL | Cloud