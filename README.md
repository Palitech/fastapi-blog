# FastAPI Blog

A small blog built with FastAPI. It renders HTML pages on the server with Jinja2 templates and the [Tabler](https://tabler.io) UI kit, and it also offers a REST API that returns JSON. Data is stored in SQLite through SQLAlchemy's async engine and `aiosqlite`, so every route is `async`.

## Features

- Home page that lists posts, newest first, with the author's profile picture
- Page for each post and a page that lists one user's posts
- Post lists load 10 at a time, with a "Load more posts" button
- Register, log in, and manage or delete your account
- Upload or remove your profile picture (JPEG, PNG, GIF or WebP, up to 5 MB)
- Create posts, and edit or delete your own, from the web pages
- REST API to create, read, update and delete users and posts, with interactive docs at `/docs`. Changes require a login token, and users can only change their own posts and account
- Light and dark mode
- Error pages for HTML routes and JSON errors for `/api` routes

## Requirements

- Python 3.14
- [uv](https://docs.astral.sh/uv/)

## Getting started

The app signs login tokens with `SECRET_KEY`, and it won't start without one. Create a `.env` file in the project root with a random key:

```bash
echo "SECRET_KEY=$(python3 -c 'import secrets; print(secrets.token_hex(32))')" > .env
```

Then install and run:

```bash
uv sync      # install dependencies
uv run dev   # start the dev server with auto-reload
```

Open http://127.0.0.1:8000. On startup the app creates `blog.db` (SQLite) in the folder you ran it from. The blog is empty until you register and write a post with the New Post button.

You can also use the interactive API docs at http://127.0.0.1:8000/docs. Create a user with `POST /api/users`, then click **Authorize** and log in with that user's email (in the `username` field) and password. Routes with a lock icon then send your token. Each endpoint has a "Try it out" button and shows the matching `curl` command.

## Routes

### Pages

| Path                     | Description           |
| ------------------------ | --------------------- |
| `/`, `/posts`            | All posts             |
| `/posts/{post_id}`       | A single post         |
| `/users/{user_id}/posts` | All posts by one user |
| `/register`, `/login`    | Create an account, log in |
| `/account`               | Update or delete your account, and change your profile picture |

### REST API

| Method | Path                         | Description                                 |
| ------ | ---------------------------- | ------------------------------------------- |
| POST   | `/api/users`                 | Create a user                               |
| POST   | `/api/users/token`           | Log in: form fields `username` (the email) and `password`; returns a token |
| GET    | `/api/users/me`              | Get the logged-in user, including email     |
| GET    | `/api/users/{user_id}`       | Get a user                                  |
| PATCH  | `/api/users/{user_id}`       | Update some of a user's fields              |
| DELETE | `/api/users/{user_id}`       | Delete a user and all of their posts        |
| PATCH  | `/api/users/{user_id}/picture` | Upload a profile picture: form field `file` |
| DELETE | `/api/users/{user_id}/picture` | Go back to the default profile picture    |
| GET    | `/api/users/{user_id}/posts` | List one user's posts                       |
| GET    | `/api/posts`                 | List all posts                              |
| POST   | `/api/posts`                 | Create a post                               |
| GET    | `/api/posts/{post_id}`       | Get a post                                  |
| PUT    | `/api/posts/{post_id}`       | Replace a post's title and content          |
| PATCH  | `/api/posts/{post_id}`       | Update a post's title or content            |
| DELETE | `/api/posts/{post_id}`       | Delete a post                               |

Post responses include the author's details in an `author` field.

The two routes that list posts return one page at a time. Use `skip` (default 0) and `limit` (default 10, at most 100) to choose the page, such as `/api/posts?skip=10&limit=10`. The response holds `posts`, `total`, `skip`, `limit` and `has_more`. Set `POSTS_PER_PAGE` in `.env` to change the default page size.

Creating, changing and deleting need an `Authorization: Bearer <token>` header, or they return 401. A new post's author is the logged-in user. Changing or deleting another user's post or account returns 403. Public user and post responses never include email addresses.

## Project structure

```
src/fastapi_blog/app/
├── main.py          # FastAPI app, HTML page routes and error handlers
├── routers/
│   ├── users.py     # /api/users endpoints
│   └── posts.py     # /api/posts endpoints
├── config.py        # paths and the shared Jinja2 templates object
├── database.py      # async SQLAlchemy engine, Base and get_db dependency
├── models.py        # User and Post tables
├── schemas.py       # Pydantic request/response models
├── templates/       # Jinja2 pages; all extend layout.html.j2
├── static/          # CSS, JS, icons, default profile picture (/static)
└── media/           # user uploads, git-ignored (/media)
```

## Development

```bash
uv run ruff check    # lint
uv run ruff format   # format
uv run ty check      # type check
uv run pytest        # run tests
```

There are no tests yet, so `uv run pytest` exits with code 5 ("no tests ran").

## Sample data

```bash
uv run python -m fastapi_blog.app.populate_db
```

This adds 6 users and 44 posts to try the blog with. **It first deletes every user, post and profile picture**, without asking. The logins are listed in `populate_db.py`.

## Roadmap

- Move from SQLite to PostgreSQL, to match a typical production setup
- Read settings such as the database URL from environment variables (`.env`)
- Database migrations
- Test suite
- CI/CD pipeline that runs linting, type checks and tests on every push
