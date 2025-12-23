# 🌍 Dockerized ETL Pipeline – REST API to SQL

## Overview
This project demonstrates an end-to-end ETL pipeline built in Python and Docker.
The pipeline extracts country-level data from a public REST API, transforms
semi-structured JSON into a relational schema, and loads it into a SQL database
for analytics-ready querying.

## Architecture
REST API → Python ETL → SQLite → SQL Validation

## Technologies Used
- Python 3
- Docker
- REST APIs
- SQL (SQLite)
- Linux (WSL)

## How It Works
1. Extract data from the REST Countries API
2. Validate and transform JSON fields
3. Create relational tables
4. Load curated data into SQLite
5. Validate results with SQL queries

## How to Run
```bash
docker build -t countries-etl .
docker run --rm -v $(pwd):/app countries-etl
