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
uv run python -m fastapi_blog.app.populate_db # sample data; DELETES all users, posts and pictures first
```

`tests/` is empty, so `uv run pytest` currently exits with code 5 ("no tests ran").

## Architecture

This is a blog that renders HTML pages on the server and also offers a REST API that returns JSON.

- **App and routes:** `src/fastapi_blog/app/main.py` creates the FastAPI app, holds the HTML page routes and the error handlers, and includes the API routers. HTML routes (`/`, `/posts`) use `include_in_schema=False`, which hides them from the API docs. REST API routes live in `app/routers/users.py` and `app/routers/posts.py`, mounted at `/api/users` and `/api/posts`; their collection routes use `""` as the path, so URLs have no trailing slash.
- **Data:** SQLite (`blog.db`, git-ignored) via SQLAlchemy 2.x's async engine and `aiosqlite`; all routes are `async` and take an `AsyncSession`. `database.py` holds the engine, `Base` and the `get_db` dependency; `models.py` defines `User` and `Post`; `schemas.py` holds the Pydantic request/response models. Tables are created in the app's `lifespan` with `Base.metadata.create_all`, and there are no migrations yet. Async sessions can't lazy-load relationships, so load `Post.author` with `selectinload` (or `refresh(..., attribute_names=["author"])`) before returning posts. Deleting a `User` cascades to their posts.
- **Images:** `static/profile_pics/default.jpg` is the fallback avatar. `image_utils.py` crops uploads to 300x300 JPEGs and saves them in `app/media/profile_pics/` (served at `/media`). Pictures change only through `PATCH` and `DELETE /api/users/{id}/picture`, which also delete the old file. The contents of `app/media/` are git-ignored, and a `.gitkeep` keeps the folder so the mount doesn't fail on a fresh clone. Use `User.image_path` instead of building image URLs by hand.
- **Pagination:** the two post list API routes take `skip` and `limit` and return `PaginatedPostsResponse`; `settings.posts_per_page` is the default page size. Sort by `date_created` and then `id`, so posts with equal dates keep one order across pages. The server renders the first page, and `setupLoadMore()` in `static/js/posts.js` adds the rest. Its `createPostHTML` must match `_post_card.html.j2` and `_post_author.html.j2`, and must pass all user text through `escapeHtml`.
- **Templates:** `app/config.py` creates one shared `templates` object. Import it from there instead of creating another. It lives outside `main.py` so routers can use it without a circular import. Pages extend `layout.html.j2`, which loads the Tabler CSS framework from a CDN and accepts an optional `title`. Post lists render each post with the `_post_card.html.j2` partial.
- **Imports:** use full paths, such as `fastapi_blog.app.config`.

## Unfinished parts

- Login tokens are JWTs kept in `localStorage` (see `static/js/auth.js`), so the server can't tell who is viewing an HTML page. Per-user UI, such as Edit and Delete on `post.html.j2`, is shown by JavaScript after `getCurrentUser()`. The API's `CurrentUser` dependency (`auth.py`) and its ownership checks are what actually protect the data.
- `uv run fastapi-blog` crashes because its entry point, `fastapi_blog.app:main`, is a module, not a function. Use `uv run dev`.
