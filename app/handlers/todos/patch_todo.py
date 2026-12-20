from app.schemas.todo import TodoPatch, TodoResponse
from app.storage.todo_store import TodoStore


async def handle_patch_todo(
    todo_id: int,
    payload: TodoPatch,
    store: TodoStore,
) -> TodoResponse:
    """Partially update an existing todo item."""
    return store.patch(todo_id, payload)
