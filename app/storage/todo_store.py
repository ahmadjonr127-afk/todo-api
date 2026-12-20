from collections.abc import Callable
from datetime import datetime, timezone
from threading import Lock
from typing import Any

from app.core.exceptions import TodoNotFoundError
from app.schemas.todo import (
    TodoCreate,
    TodoPatch,
    TodoPriority,
    TodoResponse,
    TodoUpdate,
)


class TodoStore:
    """Thread-safe in-memory storage for Todo items."""

    def __init__(self) -> None:
        self._items: dict[int, TodoResponse] = {}
        self._next_id: int = 1
        self._lock = Lock()

    def _get_or_raise(self, todo_id: int) -> TodoResponse:
        item = self._items.get(todo_id)
        if item is None:
            raise TodoNotFoundError(todo_id)
        return item

    def _apply_update(
        self,
        todo_id: int,
        updater: dict[str, Any] | Callable[[TodoResponse], dict[str, Any]],
    ) -> TodoResponse:
        with self._lock:
            existing = self._get_or_raise(todo_id)
            changes = updater(existing) if callable(updater) else updater
            updated = existing.model_copy(
                update={
                    **changes,
                    "updated_at": datetime.now(timezone.utc),
                }
            )
            self._items[todo_id] = updated
            return updated

    def create(self, data: TodoCreate) -> TodoResponse:
        """Create and store a new todo item."""
        now = datetime.now(timezone.utc)
        with self._lock:
            todo_id = self._next_id
            self._next_id += 1
            item = TodoResponse(
                id=todo_id,
                title=data.title,
                description=data.description,
                priority=data.priority,
                completed=data.completed,
                created_at=now,
                updated_at=now,
            )
            self._items[todo_id] = item
            return item

    def list(
        self,
        *,
        offset: int,
        limit: int,
        completed: bool | None = None,
        priority: TodoPriority | None = None,
        search: str | None = None,
    ) -> tuple[list[TodoResponse], int]:
        """Return a filtered, paginated slice of todo items and total matched count."""
        with self._lock:
            items = list(self._items.values())

        if completed is not None:
            items = [item for item in items if item.completed == completed]
        if priority is not None:
            items = [item for item in items if item.priority == priority]
        if search:
            needle = search.strip().lower()
            if needle:
                items = [
                    item
                    for item in items
                    if needle in item.title.lower()
                    or (item.description is not None and needle in item.description.lower())
                ]

        total = len(items)
        return items[offset : offset + limit], total

    def get_by_id(self, todo_id: int) -> TodoResponse:
        """Fetch a single todo item by ID or raise TodoNotFoundError."""
        with self._lock:
            return self._get_or_raise(todo_id)

    def update(self, todo_id: int, data: TodoUpdate) -> TodoResponse:
        """Fully replace an existing todo item's editable fields."""
        return self._apply_update(todo_id, data.model_dump())

    def patch(self, todo_id: int, data: TodoPatch) -> TodoResponse:
        """Partially update an existing todo item with only provided fields."""
        changes = data.model_dump(exclude_unset=True)
        if not changes:
            return self.get_by_id(todo_id)
        return self._apply_update(todo_id, changes)

    def toggle_complete(self, todo_id: int) -> TodoResponse:
        """Toggle the completed flag of an existing todo item."""
        return self._apply_update(
            todo_id,
            lambda existing: {"completed": not existing.completed},
        )

    def delete(self, todo_id: int) -> int:
        """Delete an existing todo item and return its ID."""
        with self._lock:
            self._get_or_raise(todo_id)
            del self._items[todo_id]
            return todo_id
