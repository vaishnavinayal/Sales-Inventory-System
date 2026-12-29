# test_env.py
from dotenv import load_dotenv
import os

load_dotenv()
print(f"DB_PASSWORD from .env: '{os.getenv('DB_PASSWORD')}'")