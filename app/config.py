#ustawienia (SECRET_KEY, DATABASE_URL)

import os

SECRET_KEY = os.getenv("SECRET_KEY", "xyz-magic-password")
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///./app.db")