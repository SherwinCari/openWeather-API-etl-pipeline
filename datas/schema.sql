CREATE TABLE IF NOT EXISTS dim_city (
    city_id SERIAL PRIMARY KEY,
    city TEXT NOT NULL,
    country TEXT NOT NULL,
    UNIQUE (city, country)
);

CREATE TABLE IF NOT EXISTS dim_weather_condition (
    condition_id SERIAL PRIMARY KEY,
    weather_main TEXT NOT NULL,
    weather_description TEXT NOT NULL,
    UNIQUE (weather_main, weather_description)
);

CREATE TABLE IF NOT EXISTS fact_weather (
    fact_id SERIAL PRIMARY KEY,
    city_id INT REFERENCES dim_city(city_id),
    condition_id INT REFERENCES dim_weather_condition(condition_id),
    timestamp TIMESTAMP NOT NULL,
    temperature NUMERIC,
    feels_like NUMERIC,
    humidity INT,
    pressure INT,
    wind_speed NUMERIC,
    clouds INT,
    UNIQUE(city_id, timestamp)
);