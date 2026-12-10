import os

from dotenv import load_dotenv

load_dotenv()  # подтягивает переменные из .env

EMAIL = os.getenv("EMAIL")
PASSWORD = os.getenv("PASSWORD")
