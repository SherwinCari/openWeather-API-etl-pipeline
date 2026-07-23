import os
from dotenv import load_dotenv
import requests


load_dotenv()

def extract_data(city):
    api_key = os.getenv("openweatherapi")
    if not api_key:
        raise ValueError("Missing OpenWeatherMap API key. Check your .env file for 'openweatherapi'.")

    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
    "q" : city,
    "appid" : api_key,
    "units" : "metric"
    }

    response = requests.get(url, params=params)

    if response.status_code != 200:
        print(f"Failed to fetch data for '{city}'. Status code: {response.status_code}, Message: {response.json().get('message', 'Unknown error')}")
        return None



    data = response.json()
    result = {
        "city": data["name"],
        "country": data["sys"]["country"],
        "temperature": data["main"]["temp"],
        "feels_like": data["main"]["feels_like"],
        "humidity": data["main"]["humidity"],
        "pressure": data["main"]["pressure"],
        "weather_main": data["weather"][0]["main"],
        "weather_description": data["weather"][0]["description"],
        "wind_speed": data["wind"]["speed"],
        "clouds": data["clouds"]["all"],
        "timestamp": data["dt"]
    }


    return result

