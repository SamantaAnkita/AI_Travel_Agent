import requests
from langchain.tools import tool
import random

@tool
def get_weather(city: str):

    """Get weather information for a city."""
    
    weather_conditions = [
        "Sunny", 
        "Cloudy", 
        "Rainy", 
        "Snowy", 
        "Windy"
        ]

    temperature = random.randint(20, 38)
    weather = random.choice(weather_conditions)

    return f"The current weather in {city} is {weather} with a temperature of {temperature}°C."


