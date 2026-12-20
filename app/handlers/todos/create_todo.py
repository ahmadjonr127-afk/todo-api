from app.schemas.todo import TodoCreate, TodoResponse
from app.storage.todo_store import TodoStore


async def handle_create_todo(payload: TodoCreate, store: TodoStore) -> TodoResponse:
    """Create and persist a new todo item."""
    return store.create(payload)
