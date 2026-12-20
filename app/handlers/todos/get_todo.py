from app.schemas.todo import TodoResponse
from app.storage.todo_store import TodoStore


async def handle_get_todo(todo_id: int, store: TodoStore) -> TodoResponse:
    """Fetch a single todo item by its ID."""
    return store.get_by_id(todo_id)
