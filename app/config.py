import os

from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))

class Settings:
    PROJECT_NAME: str = "Point of Sale (POS) API"
    PROJECT_VERSION: str = "1.0.0"
    
    DATABASE_URL: str | None = os.getenv("DATABASE_URL")

settings = Settings()
