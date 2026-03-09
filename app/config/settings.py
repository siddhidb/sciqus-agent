import os
from dotenv import load_dotenv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
load_dotenv(BASE_DIR / ".env")

ADZUNA_APP_ID = os.getenv("ADZUNA_APP_ID")
ADZUNA_APP_KEY = os.getenv("ADZUNA_APP_KEY")
ADZUNA_COUNTRY = os.getenv("ADZUNA_COUNTRY", "in")

print("DEBUG ADZUNA_APP_ID =", ADZUNA_APP_ID)
print("DEBUG ADZUNA_APP_KEY =", ADZUNA_APP_KEY)

if not ADZUNA_APP_ID or not ADZUNA_APP_KEY:
    raise RuntimeError("Missing Adzuna credentials in environment")


print("BASE_DIR =", BASE_DIR)
print("ENV FILE EXISTS =", (BASE_DIR / ".env").exists())
