from app.schemas.todo import TodoDeleteResponse
from app.storage.todo_store import TodoStore


async def handle_delete_todo(todo_id: int, store: TodoStore) -> TodoDeleteResponse:
    """Delete an existing todo item by ID."""
    deleted_id = store.delete(todo_id)
    return TodoDeleteResponse(
        message="Vazifa muvaffaqiyatli o'chirildi",
        deleted_id=deleted_id,
    )
