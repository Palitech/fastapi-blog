# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

The project uses `uv` and Python 3.14.

```bash
uv sync                                  # install dependencies
uv run dev                               # dev server with auto-reload at http://127.0.0.1:8000
uv run ruff check                        # lint
uv run ruff format                       # format
uv run ty check                          # type check
uv run pytest                            # run all tests
uv run pytest tests/test_x.py::test_name # run one test
uv build                                 # build the package
```

`tests/` is empty, so `uv run pytest` currently exits with code 5 ("no tests ran").

## Architecture

This is a blog that renders HTML pages on the server and also offers a JSON API.

- **App and routes:** `src/fastapi_blog/app/main.py` creates the FastAPI app and holds every active route. HTML routes (`/`, `/posts`) use `include_in_schema=False`, which hides them from the API docs. JSON routes start with `/api/`.
- **Data:** SQLite (`blog.db`, git-ignored) via SQLAlchemy 2.x. `database.py` holds the engine, `Base` and the `get_db` dependency; `models.py` defines `User` and `Post`; `schemas.py` holds the Pydantic request/response models. Tables are created at import time with `Base.metadata.create_all`, and there are no migrations yet.
- **Images:** `static/profile_pics/default.jpg` is the fallback avatar. User uploads will go in `app/media/` (served at `/media`). Its contents are git-ignored, and a `.gitkeep` keeps the folder so the mount doesn't fail on a fresh clone. Use `User.image_path` instead of building image URLs by hand.
- **Templates:** `app/config.py` creates one shared `templates` object. Import it from there instead of creating another. It lives outside `main.py` so routers can use it without a circular import. Pages extend `layout.html.j2`, which loads the Tabler CSS framework from a CDN and accepts an optional `title`. Post lists render each post with the `_post_card.html.j2` partial.
- **Imports:** use full paths, such as `fastapi_blog.app.config`.

## Unfinished parts

- `app/routers/posts.py` is not connected to the app. Its `/` route would also clash with the one in `main.py`, and it passes an empty post list.
- The Log in and Register buttons in the header are placeholders (`href="#"`).
- `PostCreate.user_id` is temporary until auth identifies the author.
- `uv run fastapi-blog` crashes because its entry point, `fastapi_blog.app:main`, is a module, not a function. Use `uv run dev`.
