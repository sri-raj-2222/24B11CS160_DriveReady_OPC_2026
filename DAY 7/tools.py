from langchain_core.tools import tool
import os
import requests
from dotenv import load_dotenv

load_dotenv()

@tool
def get_weather(city: str) -> str:
    """Fetch the current weather information for a given city."""
    api_key = os.getenv("WEATHER_API_KEY")
    url = "https://api.weatherapi.com/v1/current.json"
    params = {
        "key": api_key,
        "q": city
    }
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()

        data = response.json()

        location = data["location"]["name"]
        country = data["location"]["country"]
        temp_c = data["current"]["temp_c"]
        condition = data["current"]["condition"]["text"]
        return f"The current weather in {location}, {country} is {temp_c}°C with {condition}."
    except requests.RequestException:
        return {"error": "Unable to fetch weather information"}