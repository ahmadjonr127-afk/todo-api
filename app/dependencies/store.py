from typing import Annotated

from fastapi import Depends, Request

from app.storage.todo_store import TodoStore


def get_todo_store(request: Request) -> TodoStore:
    """Retrieve the application's TodoStore from app state."""
    return request.app.state.todo_store


TodoStoreDep = Annotated[TodoStore, Depends(get_todo_store)]
