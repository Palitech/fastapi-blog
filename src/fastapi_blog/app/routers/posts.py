from fastapi import APIRouter, Request

from fastapi_blog.app.config import templates

router = APIRouter()


@router.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request=request, name="home.html.j2", context={"posts": []}
    )
