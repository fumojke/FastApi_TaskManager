from fastapi import APIRouter

from app.api.router.categories import router as categories_router
from app.api.router.tasks import router as tasks_router

api_router = APIRouter()
api_router.include_router(categories_router)
api_router.include_router(tasks_router)
