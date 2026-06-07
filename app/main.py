"""
This is the main entry point of the application. It sets up the Slack bot and starts the application. 

run - python3 -m app.main
"""
from app.services.bot import setup_app

def main():
    setup_app()
    
if __name__ == '__main__':
    main()
