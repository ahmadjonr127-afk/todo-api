from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    """Health check response schema."""

    status: str = Field(..., description="Xizmat holati", examples=["ok"])
    message: str = Field(..., description="Qisqacha holat xabari")


class ErrorResponse(BaseModel):
    """Standardized error response schema."""

    detail: str = Field(..., description="Xatolik tafsiloti")
    request_id: str | None = Field(default=None, description="So'rov identifikatori")
