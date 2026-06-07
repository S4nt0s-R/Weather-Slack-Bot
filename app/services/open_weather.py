"""
This contains the fetch_weather function that interacts with the OpenWeatherMap API to retrieve weather data based on the user's request.
"""
import requests
from app.utils.logger import setup_logger
from app.utils.vault import get_secrets
from app.mapper import map_open_weather_data

secrets = get_secrets()
logger = setup_logger()

def fetch_weather(action:str, city:str) -> str:
    endpoint = f"https://api.openweathermap.org/data/2.5/{action}?q={city}&appid={secrets['API_KEY']}&units=metric"
    response = requests.get(endpoint)
    
    if response.status_code == 200:
        logger.info(f"Get {action} of {city}")
        data = response.json()
        return map_open_weather_data(data, action, city)
    else:
        logger.error(f"Error trying to {action} of {city} - {response.status_code}")
        return f"Error: Could not retrieve weather data for {city}"
        