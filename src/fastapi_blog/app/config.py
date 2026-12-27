from pathlib import Path

from fastapi.templating import Jinja2Templates
from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

# Resolves directly to src/app/
BASE_DIR = Path(__file__).resolve().parent

STATIC_DIR = BASE_DIR / "static"
TEMPLATES_DIR = BASE_DIR / "templates"
MEDIA_DIR = BASE_DIR / "media"

templates = Jinja2Templates(directory=TEMPLATES_DIR)
# Jinja only escapes .html, .htm and .xml files by default, which skips .html.j2
templates.env.autoescape = True


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
    )

    secret_key: SecretStr
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30

    max_upload_size_bytes: int = 5 * 1024 * 1024

    posts_per_page: int = 10


settings = Settings()  # type: ignore[call-arg] # Loaded from .env file
