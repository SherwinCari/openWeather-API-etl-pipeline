# OpenWeather API ETL Pipeline

A Python ETL pipeline that extracts real-time weather data from the [OpenWeatherMap API](https://openweathermap.org/api), transforms it into a clean, structured format, and loads it into a PostgreSQL data warehouse using a star schema.

## Overview

This project pulls current weather data for a set of cities, cleans and normalizes it with pandas, and loads it into PostgreSQL using an incremental, deduplicated write pattern (`ON CONFLICT DO NOTHING` on unique keys) so the pipeline can be re-run safely without creating duplicate records.

## Architecture

```
OpenWeatherMap API  →  Extract (requests)  →  Transform (pandas)  →  Load (SQLAlchemy)  →  PostgreSQL
```

**Data warehouse schema (star schema):**

| Table | Purpose |
|---|---|
| `dim_city` | Unique cities (city, country) |
| `dim_weather_condition` | Unique weather conditions (weather_main, weather_description) |
| `fact_weather` | Weather observations, linked to `dim_city` and `dim_weather_condition` via foreign keys, unique on `(city_id, timestamp)` |
| `source_table` | Raw/staged data appended before dimensional modeling |

## Tech Stack

- **Python** — extraction and transformation logic
- **pandas** — data cleaning and reshaping
- **SQLAlchemy** — database connectivity and parameterized SQL execution
- **PostgreSQL** — data warehouse storage
- **python-dotenv** — environment variable / credential management

## Features

- Extracts live weather data (temperature, feels-like, humidity, pressure, wind speed, cloud cover, and weather condition) from the OpenWeatherMap API
- Converts timestamps to local time (Asia/Manila)
- Normalizes data into dimension and fact tables
- deduplicated loads via `ON CONFLICT DO NOTHING`, backed by unique constraints on natural keys
- Environment-based configuration via `.env` (no hardcoded credentials)

## Setup

1. Clone the repo:
   ```bash
   git clone https://github.com/SherwinCari/openWeather-API-etl-pipeline.git
   cd openWeather-API-etl-pipeline
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file in the project root:
   ```env
   OPENWEATHER_API_KEY=your_api_key_here
   PGUSER=your_postgres_user
   PGPASSWORD=your_postgres_password
   PGHOST=your_postgres_host
   PGDATABASE=your_postgres_database
   ```

4. Set up the database schema by running the codes from datas\schema.sql

5. Run the pipeline:
   ```bash
   python src/main.py
   ```

## Project Structure

```
├── datas/
|   ├──schema.sql    # Postgresql Database design
|
├── src/
│   ├── main.py        # Entry point — orchestrates extract → transform → load
│   ├── extract.py      # Pulls data from OpenWeatherMap API
│   ├── transform.py     # Cleans and reshapes raw data with pandas
│   └── load.py           # Loads dimension and fact tables into PostgreSQL
├── .env                 # Local credentials (not committed)
└── requirements.txt
```

## Roadmap

Planned improvements to move this from a script-based pipeline to a fully orchestrated data platform:

- [ ] **Apache Airflow** — replace manual execution with scheduled, monitored DAGs (per days  extraction runs, retries, failure alerting, task-level logging)
- [ ] **Power BI** — build interactive dashboards and reports on top of the warehouse for visualizing weather trends, city comparisons, and historical patterns
- [ ] Data quality checks / validation layer before load
- [ ] Support for additional cities/regions via config file instead of hardcoded lists
- [ ] Historical backfill support
