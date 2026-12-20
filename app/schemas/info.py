from pydantic import BaseModel, Field


class AppInfoResponse(BaseModel):
    """Application metadata returned by GET /info."""

    app_name: str = Field(..., description="Ilova nomi", examples=["Todo API"])
    app_version: str = Field(..., description="Ilova versiyasi", examples=["1.0.0"])
    debug: bool = Field(..., description="Debug rejimi holati", examples=[True])
