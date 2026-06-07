"""
This contains the data handler function that processes the weather data received from the OpenWeatherMap API 
and formats it into a user-friendly message for the Slack bot to respond with.
"""
from datetime import datetime
from app.utils.logger import setup_logger

logger = setup_logger()

def map_open_weather_data(data:list, action:str, city:str) -> str:
    today = datetime.now().strftime("%Y-%m-%d")
    
    if action == "weather":
        temperature_data = data.get("main", [])
        logger.debug(f"Processing the current weather data for {city}...")
        message = f"Current Weather in {city}\nTemperature: {temperature_data["temp"]}°C (feels like {temperature_data["feels_like"]}°C)"
        logger.info(message)
        return message
    elif action == "forecast":
        logger.debug(f"Processing the 5 day forecast weather data for {city}...")
        latest_per_day = {}
        
        for day in data["list"]:
            date = day["dt_txt"].split()[0]
            if date == today:
                continue
            latest_per_day[date] = day
            
        daily_latest_forecast = list(latest_per_day.values())
        message = f"\n5-Day Forecast for {city}:\n"
        
        for daily in daily_latest_forecast:
            date = daily.get("dt_txt", [])
            temperature_data = daily.get("main", [])
            message += f"{date}: {temperature_data["temp"]}°C (feels like {temperature_data["feels_like"]}°C)\n"
            
        logger.info(message)
        return message
    
    return "Error processing the data"