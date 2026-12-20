"""Application HTTP middlewares."""

from fastapi import FastAPI

from app.core.config import Settings
from app.middleware.cors import setup_cors_middleware
from app.middleware.logging import RequestLoggingMiddleware
from app.middleware.timing import ProcessTimeMiddleware


def register_middlewares(app: FastAPI, settings: Settings) -> None:
    """Attach timing, request logging, and CORS middlewares to the FastAPI app."""
    app.add_middleware(ProcessTimeMiddleware)
    app.add_middleware(RequestLoggingMiddleware)
    setup_cors_middleware(app, settings)


__all__ = [
    "ProcessTimeMiddleware",
    "RequestLoggingMiddleware",
    "register_middlewares",
    "setup_cors_middleware",
]
