import logging

import uvicorn
from fastapi import FastAPI

from app.core.config import Settings, get_settings
from app.handlers import register_exception_handlers
from app.middleware import register_middlewares
from app.routers import register_routers
from app.storage import TodoStore

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)


def create_app(custom_settings: Settings | None = None) -> FastAPI:
    """Create and configure the FastAPI application instance."""
    settings = custom_settings or get_settings()

    application = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        debug=settings.debug,
        description="Vazifalarni boshqarish uchun modulli Todo API (routers, handlers, middleware).",
    )

    if custom_settings is not None:
        application.dependency_overrides[get_settings] = lambda: settings

    application.state.todo_store = TodoStore()

    register_middlewares(application, settings)
    register_exception_handlers(application)
    register_routers(application)

    return application


app = create_app()


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
