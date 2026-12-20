from typing import Annotated

from fastapi import APIRouter, Path, Query, status

from app.dependencies.pagination import PaginationDep
from app.dependencies.store import TodoStoreDep
from app.handlers.todos import (
    handle_create_todo,
    handle_delete_todo,
    handle_get_todo,
    handle_list_todos,
    handle_patch_todo,
    handle_toggle_todo,
    handle_update_todo,
)
from app.schemas.common import ErrorResponse
from app.schemas.todo import (
    TodoCreate,
    TodoDeleteResponse,
    TodoListResponse,
    TodoPatch,
    TodoPriority,
    TodoResponse,
    TodoUpdate,
)

router = APIRouter(
    prefix="/todos",
    tags=["Vazifalar"],
)

TodoIdPath = Annotated[int, Path(..., ge=1, description="Vazifa ID si")]
NOT_FOUND_RESPONSE = {404: {"model": ErrorResponse, "description": "Vazifa topilmadi"}}


@router.post(
    "",
    response_model=TodoResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Yangi vazifa yaratish",
)
async def create_todo(payload: TodoCreate, store: TodoStoreDep) -> TodoResponse:
    """Create a new todo task."""
    return await handle_create_todo(payload=payload, store=store)


@router.get(
    "",
    response_model=TodoListResponse,
    summary="Vazifalar ro'yxatini olish",
)
async def list_todos(
    pagination: PaginationDep,
    store: TodoStoreDep,
    completed: bool | None = Query(
        default=None,
        description="Bajarilganlik holati bo'yicha filtr",
    ),
    priority: TodoPriority | None = Query(
        default=None,
        description="Muhimlik darajasi bo'yicha filtr",
    ),
    search: str | None = Query(
        default=None,
        min_length=1,
        max_length=100,
        description="Sarlavha yoki tavsif bo'yicha qidiruv",
    ),
) -> TodoListResponse:
    """List todo items with pagination and optional filters."""
    return await handle_list_todos(
        pagination=pagination,
        store=store,
        completed=completed,
        priority=priority,
        search=search,
    )


@router.get(
    "/{todo_id}",
    response_model=TodoResponse,
    responses=NOT_FOUND_RESPONSE,
    summary="Bitta vazifani olish",
)
async def get_todo(todo_id: TodoIdPath, store: TodoStoreDep) -> TodoResponse:
    """Fetch a single todo task by ID."""
    return await handle_get_todo(todo_id=todo_id, store=store)


@router.put(
    "/{todo_id}",
    response_model=TodoResponse,
    responses=NOT_FOUND_RESPONSE,
    summary="Vazifani to'liq yangilash",
)
async def update_todo(
    todo_id: TodoIdPath,
    payload: TodoUpdate,
    store: TodoStoreDep,
) -> TodoResponse:
    """Replace all editable fields of an existing todo task."""
    return await handle_update_todo(todo_id=todo_id, payload=payload, store=store)


@router.patch(
    "/{todo_id}",
    response_model=TodoResponse,
    responses=NOT_FOUND_RESPONSE,
    summary="Vazifani qisman yangilash",
)
async def patch_todo(
    todo_id: TodoIdPath,
    payload: TodoPatch,
    store: TodoStoreDep,
) -> TodoResponse:
    """Update one or more fields of an existing todo task."""
    return await handle_patch_todo(todo_id=todo_id, payload=payload, store=store)


@router.patch(
    "/{todo_id}/toggle",
    response_model=TodoResponse,
    responses=NOT_FOUND_RESPONSE,
    summary="Vazifa bajarilganlik holatini almashtirish",
)
async def toggle_todo(todo_id: TodoIdPath, store: TodoStoreDep) -> TodoResponse:
    """Toggle completed status for a todo task."""
    return await handle_toggle_todo(todo_id=todo_id, store=store)


@router.delete(
    "/{todo_id}",
    response_model=TodoDeleteResponse,
    responses=NOT_FOUND_RESPONSE,
    summary="Vazifani o'chirish",
)
async def delete_todo(todo_id: TodoIdPath, store: TodoStoreDep) -> TodoDeleteResponse:
    """Delete an existing todo task by ID."""
    return await handle_delete_todo(todo_id=todo_id, store=store)
