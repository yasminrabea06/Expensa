import os
from pathlib import Path

from dotenv import load_dotenv


# Project root directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Load environment variables from .env
load_dotenv(BASE_DIR / ".env")


class Settings:
    """Application configuration settings."""

    APP_NAME: str = "Expensa"

    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")

    GEMINI_MODEL: str = os.getenv(
        "GEMINI_MODEL",
        "gemini-2.5-flash"
    )

    DATABASE_PATH: Path = BASE_DIR / os.getenv(
        "DATABASE_PATH",
        "data/expensa.db"
    )


settings = Settings()