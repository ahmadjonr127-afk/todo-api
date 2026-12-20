from fastapi import APIRouter

from app.core.config import SettingsDep
from app.handlers.info import handle_get_info, handle_health_check
from app.schemas.common import HealthResponse
from app.schemas.info import AppInfoResponse

router = APIRouter(tags=["Ilova"])


@router.get(
    "/",
    response_model=HealthResponse,
    summary="Ilova holatini tekshirish",
)
async def health_check(settings: SettingsDep) -> HealthResponse:
    """Basic root endpoint confirming the API is up."""
    return await handle_health_check(settings)


@router.get(
    "/info",
    response_model=AppInfoResponse,
    summary="Ilova haqida ma'lumot",
)
async def get_info(settings: SettingsDep) -> AppInfoResponse:
    """Return application name, version, and debug status."""
    return await handle_get_info(settings)
