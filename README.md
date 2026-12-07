# FastAPI Blog

A small blog built with FastAPI. It renders HTML pages on the server with Jinja2 templates and the [Tabler](https://tabler.io) UI kit, and it also offers a JSON API. Data is stored in SQLite through SQLAlchemy.

## Features

- Home page that lists every post with the author's profile picture
- Page for each post and a page that lists one user's posts
- JSON API to create and read users and posts, with interactive docs at `/docs`
- Light and dark mode
- Error pages for HTML routes and JSON errors for `/api` routes

Log in and Register buttons are in the header, but they don't do anything yet.

## Requirements

- Python 3.14
- [uv](https://docs.astral.sh/uv/)

## Getting started

```bash
uv sync      # install dependencies
uv run dev   # start the dev server with auto-reload
```

Open http://127.0.0.1:8000. On the first start the app creates `blog.db` (SQLite) in the folder you ran it from. The blog is empty until you add users and posts through the API.

### Adding sample data

```bash
curl -X POST http://127.0.0.1:8000/api/users/ \
  -H "Content-Type: application/json" \
  -d '{"username": "jane", "email": "jane@example.com"}'

curl -X POST http://127.0.0.1:8000/api/posts/ \
  -H "Content-Type: application/json" \
  -d '{"title": "Hello world", "content": "My first post.", "user_id": 1}'
```

You can also send these requests from the interactive docs at http://127.0.0.1:8000/docs.

## Routes

### Pages

| Path                     | Description           |
| ------------------------ | --------------------- |
| `/`, `/posts`            | All posts             |
| `/posts/{post_id}`       | A single post         |
| `/users/{user_id}/posts` | All posts by one user |

### JSON API

| Method | Path                         | Description                |
| ------ | ---------------------------- | -------------------------- |
| POST   | `/api/users/`                | Create a user              |
| GET    | `/api/users/{user_id}`       | Get a user                 |
| GET    | `/api/users/{user_id}/posts` | List one user's posts      |
| GET    | `/api/posts/`                | List all posts             |
| POST   | `/api/posts/`                | Create a post              |
| GET    | `/api/posts/{post_id}`       | Get a post                 |

For now, `POST /api/posts/` takes the author's `user_id` in the request body. It will come from the logged-in user once authentication exists.

## Project structure

```
src/fastapi_blog/app/
├── main.py          # FastAPI app, routes and error handlers
├── config.py        # paths and the shared Jinja2 templates object
├── database.py      # SQLAlchemy engine, Base and get_db dependency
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

## Roadmap

- User registration and login
- Profile picture uploads
- Create, edit and delete posts from the web pages
- Move from SQLite to PostgreSQL, to match a typical production setup
- Read settings such as the database URL from environment variables (`.env`)
- Database migrations
- Test suite
- CI/CD pipeline that runs linting, type checks and tests on every push
