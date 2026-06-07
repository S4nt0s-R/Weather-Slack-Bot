"""
This contains the setup for the Slack bot using the Slack Bolt framework.
It initializes the bot, sets up event handlers for messages and commands, and defines a global error handler to catch any exceptions that occur during the bot's operation. 
The bot listens for specific commands (like /jumo_weather) to fetch weather information and responds to users in Slack accordingly.
"""
from slack_bolt import App
from app.utils.logger import setup_logger
from app.services.open_weather import fetch_weather
from app.utils.vault import get_secrets

logger = setup_logger()

secrets = get_secrets()

app = App(token=secrets["SLACK_BOT_TOKEN"], signing_secret=secrets["SLACK_SIGNING_SECRET"], logger=logger)

def setup_app():
    app.start(port=3000)
    
@app.message("Hello")
def hello(message: dict, say: callable) -> None:
    logger.debug("Sending Hello message to the user...")
    say(f"Hello <@{message["user"]}>")
    
@app.event("message")
def handle_message_events(body, logger):
    logger.info(body)
  
@app.error
def global_error_handler(error: Exception, body: dict, logger: callable):
    logger.exception(f"Global error handler caught exception: {error}")

@app.command("/jumo_weather")
def weather_command_handler(ack: callable, command: dict, respond: callable) -> None:
    try:
        ack()
        logger.debug(f"Weather command received: {command}")
        city = command.get("text", "").strip()
        
        if not city:
            respond("Error: Please provide a city name. Usage: /jumo_weather [city]")
            return
        
        logger.info(f"Fetching weather for city: {city}")
        message = fetch_weather("weather", city) + fetch_weather("forecast", city)
        respond(f"{message}")
    except Exception as e:
        logger.exception(f"Error in weather_command_handler: {e}")
        respond(f"Error: Failed to fetch weather. Please try again later.")