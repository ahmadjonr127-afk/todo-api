from app.schemas.todo import TodoResponse
from app.storage.todo_store import TodoStore


async def handle_toggle_todo(todo_id: int, store: TodoStore) -> TodoResponse:
    """Toggle completion status for a single todo item."""
    return store.toggle_complete(todo_id)
