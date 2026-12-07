"""All environment settings in one place.

Values come from environment variables (or a .env file), with safe defaults
for the public Toolshop site. This lets the same tests run against the public
site, a local Docker copy, or a CI environment without code changes.
"""
import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    base_url: str = os.getenv("BASE_URL", "https://practicesoftwaretesting.com")
    api_url: str = os.getenv("API_URL", "https://api.practicesoftwaretesting.com")
    customer_email: str = os.getenv("CUSTOMER_EMAIL", "customer@practicesoftwaretesting.com")
    customer_password: str = os.getenv("CUSTOMER_PASSWORD", "welcome01")


settings = Settings()
