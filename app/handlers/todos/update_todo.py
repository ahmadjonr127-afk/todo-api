from app.schemas.todo import TodoResponse, TodoUpdate
from app.storage.todo_store import TodoStore


async def handle_update_todo(
    todo_id: int,
    payload: TodoUpdate,
    store: TodoStore,
) -> TodoResponse:
    """Fully update an existing todo item."""
    return store.update(todo_id, payload)
