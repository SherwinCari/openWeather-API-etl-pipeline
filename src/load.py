import os
import pandas as pd
import psycopg2
from dotenv import load_dotenv
from sqlalchemy import create_engine,text


load_dotenv()

engine = create_engine(f"postgresql://{os.getenv('PGUSER')}:{os.getenv('PGPASSWORD')}@{os.getenv('PGHOST')}/{os.getenv('PGDATABASE')}?sslmode=require")


def load_data(df:pd.DataFrame):
    with engine.begin() as conn: #auti=o commit in database

        # --- dim_city ---
        cities = df[["city", "country"]].drop_duplicates()
        for _, row in cities.iterrows():
            conn.execute(text("INSERT INTO dim_city(city, country) VALUES (:city, :country) ON CONFLICT (city, country) DO NOTHING"), {"city": row['city'], "country": row["country"]})

        # === dim_weather_condition ===
        condition = df[["weather_main", "weather_description"]].drop_duplicates()
        for _, row in condition.iterrows():
            conn.execute(text("INSERT INTO dim_weather_condition(weather_main, weather_description) VALUES (:weather, :desc) ON CONFLICT (weather_main,weather_description) DO NOTHING"), {"weather": row["weather_main"], "desc": row["weather_description"]})

        cityId = pd.read_sql("SELECT city_id, city, country FROM dim_city", conn)
        conditionId = pd.read_sql("SELECT condition_id, weather_main, weather_description FROM dim_weather_condition", conn)

        merged = df.merge(cityId, on=["city", "country"]) \
            .merge(conditionId, on=["weather_main", "weather_description"])
        
         # --- fact_weather ---
        for _, row in merged.iterrows():
            conn.execute(text("""
                INSERT INTO fact_weather
                (city_id, condition_id, timestamp, temperature, feels_like, humidity, pressure, wind_speed, clouds)
                VALUES (:city_id, :condition_id, :timestamp, :temperature, :feels_like, :humidity, :pressure, :wind_speed, :clouds)
                ON CONFLICT (city_id, timestamp) DO NOTHING
            """), {
                "city_id": row["city_id"], "condition_id": row["condition_id"],
                "timestamp": row["timestamp"], "temperature": row["temperature"],
                "feels_like": row["feels_like"], "humidity": row["humidity"],
                "pressure": row["pressure"], "wind_speed": row["wind_speed"],
                "clouds": row["clouds"]
            })


    df.to_sql("source_table", engine, if_exists="append", index=False) 
