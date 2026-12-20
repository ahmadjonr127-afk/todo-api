from datetime import datetime
from enum import Enum

from pydantic import BaseModel, ConfigDict, Field, field_validator


def _normalize_title(value: str) -> str:
    """Strip surrounding whitespace and ensure a non-empty todo title."""
    cleaned = value.strip()
    if not cleaned:
        raise ValueError("Vazifa sarlavhasi bo'sh bo'lishi mumkin emas")
    return cleaned


class TodoPriority(str, Enum):
    """Allowed priority levels for a todo item."""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class TodoBase(BaseModel):
    """Shared fields for creating and updating todo items."""

    title: str = Field(
        ...,
        min_length=1,
        max_length=200,
        description="Vazifa sarlavhasi",
        examples=["FastAPI routerlarini ajratish"],
    )
    description: str | None = Field(
        default=None,
        max_length=1000,
        description="Vazifa haqida qo'shimcha ma'lumot",
        examples=["app/routers/todos.py faylini yaratish va main.py ga ulash"],
    )
    priority: TodoPriority = Field(
        default=TodoPriority.MEDIUM,
        description="Vazifa muhimlik darajasi",
        examples=[TodoPriority.MEDIUM],
    )

    @field_validator("title")
    @classmethod
    def validate_title(cls, value: str) -> str:
        return _normalize_title(value)


class TodoCreate(TodoBase):
    """Request schema for creating a new todo item."""

    completed: bool = Field(
        default=False,
        description="Vazifa bajarilganlik holati",
        examples=[False],
    )


class TodoUpdate(TodoBase):
    """Request schema for full replacement (PUT) of a todo item."""

    completed: bool = Field(
        ...,
        description="Vazifa bajarilganlik holati",
        examples=[True],
    )


class TodoPatch(BaseModel):
    """Request schema for partial update (PATCH) of a todo item."""

    title: str | None = Field(
        default=None,
        min_length=1,
        max_length=200,
        description="Yangi sarlavha",
        examples=["Yangilangan vazifa"],
    )
    description: str | None = Field(
        default=None,
        max_length=1000,
        description="Yangi tavsif",
    )
    priority: TodoPriority | None = Field(
        default=None,
        description="Yangi muhimlik darajasi",
    )
    completed: bool | None = Field(
        default=None,
        description="Bajarilganlik holati",
    )

    @field_validator("title")
    @classmethod
    def validate_title(cls, value: str | None) -> str:
        if value is None:
            raise ValueError("Vazifa sarlavhasi null bo'lishi mumkin emas")
        return _normalize_title(value)


class TodoResponse(TodoBase):
    """Response schema representing a single todo item."""

    id: int = Field(..., description="Vazifa identifikatori", examples=[1])
    completed: bool = Field(..., description="Bajarilganlik holati", examples=[False])
    created_at: datetime = Field(..., description="Yaratilgan vaqti (UTC)")
    updated_at: datetime = Field(..., description="Oxirgi yangilangan vaqti (UTC)")

    model_config = ConfigDict(from_attributes=True)


class TodoListResponse(BaseModel):
    """Paginated response schema for listing todo items."""

    items: list[TodoResponse] = Field(..., description="Vazifalar ro'yxati")
    total: int = Field(..., ge=0, description="Umumiy vazifalar soni")
    page: int = Field(..., ge=1, description="Joriy sahifa raqami")
    limit: int = Field(..., ge=1, description="Sahifa hajmi")
    pages: int = Field(..., ge=0, description="Umumiy sahifalar soni")


class TodoDeleteResponse(BaseModel):
    """Response schema returned after deleting a todo item."""

    message: str = Field(..., description="Natija xabari")
    deleted_id: int = Field(..., description="O'chirilgan vazifa ID si")
