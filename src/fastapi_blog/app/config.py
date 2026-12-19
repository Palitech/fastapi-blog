from pathlib import Path

from fastapi.templating import Jinja2Templates

# Resolves directly to src/app/
BASE_DIR = Path(__file__).resolve().parent

STATIC_DIR = BASE_DIR / "static"
TEMPLATES_DIR = BASE_DIR / "templates"
MEDIA_DIR = BASE_DIR / "media"

templates = Jinja2Templates(directory=TEMPLATES_DIR)
# Jinja only escapes .html, .htm and .xml files by default, which skips .html.j2
templates.env.autoescape = True
