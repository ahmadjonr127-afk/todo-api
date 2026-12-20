import math

from app.dependencies.pagination import PaginationParams
from app.schemas.todo import TodoListResponse, TodoPriority
from app.storage.todo_store import TodoStore


async def handle_list_todos(
    *,
    pagination: PaginationParams,
    store: TodoStore,
    completed: bool | None = None,
    priority: TodoPriority | None = None,
    search: str | None = None,
) -> TodoListResponse:
    """Return paginated and optionally filtered list of todo items."""
    items, total = store.list(
        offset=pagination.offset,
        limit=pagination.limit,
        completed=completed,
        priority=priority,
        search=search,
    )
    pages = math.ceil(total / pagination.limit) if total > 0 else 0
    return TodoListResponse(
        items=items,
        total=total,
        page=pagination.page,
        limit=pagination.limit,
        pages=pages,
    )
