# OpenWeather API ETL Pipeline

A Python ETL pipeline that extracts real-time weather data from the [OpenWeatherMap API](https://openweathermap.org/api), transforms it into a clean, structured format, and loads it into a PostgreSQL data warehouse using a star schema.

> This project now runs through Apache Airflow. The `weather_etl_pipeline` DAG orchestrates the extract, transform, and load tasks on a daily schedule.

## Overview

This project pulls current weather data for a set of cities, cleans and normalizes it with pandas, and loads it into PostgreSQL using an incremental, deduplicated write pattern (`ON CONFLICT DO NOTHING` on unique keys) so the pipeline can be re-run safely without creating duplicate records.

## Architecture

```
OpenWeatherMap API -> Airflow Extract Task -> Transform Task -> Load Task -> PostgreSQL
```

**Data warehouse schema (star schema):**

| Table | Purpose |
|---|---|
| `dim_city` | Unique cities (city, country) |
| `dim_weather_condition` | Unique weather conditions (weather_main, weather_description) |
| `fact_weather` | Weather observations, linked to `dim_city` and `dim_weather_condition` via foreign keys, unique on `(city_id, timestamp)` |
| `source_table` | Raw/staged data appended before dimensional modeling |

## Tech Stack

- **Python** - extraction and transformation logic
- **Apache Airflow** - DAG scheduling and task orchestration
- **pandas** - data cleaning and reshaping
- **SQLAlchemy** - database connectivity and parameterized SQL execution
- **PostgreSQL** - data warehouse storage
- **python-dotenv** - environment variable / credential management
- **Docker Compose** - local Airflow setup

## Features

- Extracts live weather data (temperature, feels-like, humidity, pressure, wind speed, cloud cover, and weather condition) from the OpenWeatherMap API
- Converts timestamps to local time (Asia/Manila)
- Normalizes data into dimension and fact tables
- Deduplicated loads via `ON CONFLICT DO NOTHING`, backed by unique constraints on natural keys
- Runs the extract, transform, and load steps as an Airflow DAG on a daily schedule
- Environment-based configuration via `.env` (no hardcoded credentials)

## Setup

1. Clone the repo:
   ```bash
   git clone https://github.com/SherwinCari/openWeather-API-etl-pipeline.git
   cd openWeather-API-etl-pipeline
   ```

2. Create a `.env` file from `.env.example` and add your own values:
   ```env
   openweatherapi=your_api_key_here
   PGUSER=your_postgres_user
   PGPASSWORD=your_postgres_password
   PGHOST=your_postgres_host
   PGDATABASE=your_postgres_database
   AIRFLOW_DB_CONN=your_airflow_metadata_database_connection
   ```

3. Set up the database schema by running the code from `datas/schema.sql`.

4. Build and start Airflow:
   ```bash
   docker compose up --build
   ```

5. Open the Airflow UI at `http://localhost:8080` and trigger the `weather_etl_pipeline` DAG, or wait for its daily schedule.

Never commit `.env` or share its values.

## Project Structure

```
├── airflow/
│   └── dags/
│       ├── src/
│       │   ├── extract.py      # Pulls data from OpenWeatherMap API
│       │   ├── transform.py    # Cleans and reshapes raw data with pandas
│       │   └── load.py         # Loads dimension and fact tables into PostgreSQL
│       └── weather_etl.py      # Airflow DAG definition
├── datas/
│   └── schema.sql              # PostgreSQL database design
├── .env                       # Local credentials (not committed)
├── .env.example               # Environment variable template
├── docker-compose.yaml        # Local Airflow service definition
├── Dockerfile                 # Airflow image definition
├── requirements.txt
└── README.md
```

Airflow logs, metadata databases, generated configuration, Python caches, and other runtime files are ignored by Git.

## Roadmap

- [x] **Apache Airflow** - schedule and orchestrate the ETL pipeline with task-level logging
- [ ] **Power BI** - build interactive dashboards and reports on top of the warehouse for visualizing weather trends and city comparisons
- [ ] Data quality checks / validation layer before load
- [ ] Support for additional cities/regions via config file instead of hardcoded lists
- [ ] Make the system live for 24/7 data reports and analysis
