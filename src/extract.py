import os
from dotenv import load_dotenv
import requests


load_dotenv()

def extract_data(city):
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
    "q" : city,
    "appid" : os.getenv("openweatherapi"),
    "units" : "metric"
    }

    response = requests.get(url, params=params)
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

