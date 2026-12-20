from app.core.config import Settings
from app.schemas.common import HealthResponse
from app.schemas.info import AppInfoResponse


async def handle_get_info(settings: Settings) -> AppInfoResponse:
    """Return application name, version, and debug mode from Settings."""
    return AppInfoResponse(
        app_name=settings.app_name,
        app_version=settings.app_version,
        debug=settings.debug,
    )


async def handle_health_check(settings: Settings) -> HealthResponse:
    """Return basic service availability status."""
    return HealthResponse(
        status="ok",
        message=f"{settings.app_name} ishlayapti",
    )
