from fastapi import APIRouter
from app.api.endpoints import blogs
router = APIRouter()

router.include_router(blogs.router)