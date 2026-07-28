# dags/weather_etl_dag.py
from airflow.sdk import dag, task
from datetime import datetime

from src.extract import extract_data
from src.transform import transform_data
from src.load import load_data

CITIES = [
    "Manila", "Cebu City", "Davao City", "Baguio", "Iloilo City",
    "Tokyo", "New York", "London", "Sydney", "Dubai"
]

@dag(
    schedule="@daily",
    start_date=datetime(2026, 1, 1),
    catchup=False,
    max_active_runs=1,
    tags=["weather-etl"],
)
def weather_etl_pipeline():

    @task
    def extract():
        raw = [extract_data(city) for city in CITIES]
        # drop failed calls (extract_data returns None on error)
        return [r for r in raw if r is not None]

    @task
    def transform(raw_data: list):
        df = transform_data(raw_data)
        df["timestamp"] = df["timestamp"].astype(str)  
        return df.to_dict(orient="records")  # XCom needs JSON-serializable data

    @task
    def load(clean_records: list):
        import pandas as pd
        df = pd.DataFrame(clean_records)
        load_data(df)

    load(transform(extract()))

weather_etl_pipeline()