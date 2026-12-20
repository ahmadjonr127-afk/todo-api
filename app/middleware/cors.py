from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import Settings


def setup_cors_middleware(app: FastAPI, settings: Settings) -> None:
    """Configure Cross-Origin Resource Sharing (CORS) middleware."""
    origins = ["*"] if settings.debug else []
    app.add_middleware(
        CORSMiddleware,
        allow_origins=origins,
        allow_credentials=False,
        allow_methods=["*"],
        allow_headers=["*"],
    )
