import uvicorn
from fastapi import FastAPI, HTTPException, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from starlette.exceptions import HTTPException as StarletteHTTPException

# from fastapi.templating import Jinja2Templates
from fastapi_blog.app.config import STATIC_DIR, templates

app = FastAPI()

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

posts: list[dict] = [
    {
        "id": 1,
        "author": "Terry Lovegrove",
        "title": "First Post Title. This gets truncated after 50 characters.",
        "content": "This is the content of the first post.",
        "date_created": "2023-01-01",
    },
    {
        "id": 2,
        "author": "John Sample",
        "title": "Second Post Title",
        "content": "This is the content of the second post.",
        "date_created": "2023-01-03",
    },
    {
        "id": 3,
        "author": "Terry Lovegrove",
        "title": "Third Post Title",
        "content": "This is the content of the third post.",
        "date_created": "2023-01-05",
    },
]


@app.get("/", include_in_schema=False, name="home")
@app.get("/posts", include_in_schema=False, name="posts")
def home(request: Request):
    return templates.TemplateResponse(request, "home.html.j2", {"posts": posts})


@app.get("/posts/{post_id}", include_in_schema=False, name="post_detail")
def get_post(request: Request, post_id: int):
    for post in posts:
        if post.get("id") == post_id:
            title = (
                post["title"][:50] + "..." if len(post["title"]) > 50 else post["title"]
            )
            return templates.TemplateResponse(
                request, "post.html.j2", {"post": post, "title": title}
            )
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")


@app.get("/api/posts/")
def get_api_posts():
    return posts


@app.get("/api/posts/{post_id}")
def get_api_post(post_id: int):
    for post in posts:
        if post.get("id") == post_id:
            return post
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")


@app.exception_handler(StarletteHTTPException)
def general_http_exception_handler(request: Request, exc: StarletteHTTPException):
    message = (
        exc.detail
        if isinstance(exc.detail, str)
        else "An error occurred while processing your request. Check your request and try again."
    )

    if request.url.path.startswith("/api"):
        return JSONResponse(
            status_code=exc.status_code,
            content={"detail": message},
        )

    return templates.TemplateResponse(
        request,
        "error.html.j2",
        {
            "status_code": exc.status_code,
            "title": exc.status_code,
            "message": message,
        },
        status_code=exc.status_code,
    )


@app.exception_handler(RequestValidationError)
def validation_exception_handler(request: Request, exc: RequestValidationError):
    if request.url.path.startswith("/api"):
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            content={"detail": exc.errors()},
        )

    return templates.TemplateResponse(
        request,
        "error.html.j2",
        {
            "status_code": status.HTTP_422_UNPROCESSABLE_CONTENT,
            "title": status.HTTP_422_UNPROCESSABLE_CONTENT,
            "message": "Invalid request. Check your inputs and try again.",
        },
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
    )


def dev():
    uvicorn.run("fastapi_blog.app.main:app", host="127.0.0.1", port=8000, reload=True)
