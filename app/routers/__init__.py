"""FastAPI APIRouter modules and registration helper."""

from fastapi import FastAPI

from app.routers.info import router as info_router
from app.routers.todos import router as todos_router


def register_routers(app: FastAPI) -> None:
    """Include all API routers in the FastAPI application."""
    app.include_router(info_router)
    app.include_router(todos_router)


__all__ = ["info_router", "register_routers", "todos_router"]
