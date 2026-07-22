from extract import extract_data
from transform import transform_data
from load import load_data


def run():
    cities = [
        "Manila",
        "Cebu City",
        "Davao City",
        "Baguio",
        "Iloilo City",
        "Tokyo",
        "New York",
        "London",
        "Sydney",
        "Dubai"
    ]

    raw_data = [extract_data(city) for city in cities]

    clean = transform_data(raw_data)

    load_data(clean)

run()