# ustawienia (SECRET_KEY, DATABASE_URL)

import os

from dotenv import load_dotenv

load_dotenv()

SECRET_KEY = os.environ[
    "SECRET_KEY"
]  # zwraca tekst albo od razu rzuca błąd, gdy zmiennej brakuje
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///./app.db")

ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30
REFRESH_TOKEN_EXPIRE_DAYS = 7
