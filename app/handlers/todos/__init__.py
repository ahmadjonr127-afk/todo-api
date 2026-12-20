"""Individual todo task handlers separated by operation."""

from app.handlers.todos.create_todo import handle_create_todo
from app.handlers.todos.delete_todo import handle_delete_todo
from app.handlers.todos.get_todo import handle_get_todo
from app.handlers.todos.list_todos import handle_list_todos
from app.handlers.todos.patch_todo import handle_patch_todo
from app.handlers.todos.toggle_todo import handle_toggle_todo
from app.handlers.todos.update_todo import handle_update_todo

__all__ = [
    "handle_create_todo",
    "handle_delete_todo",
    "handle_get_todo",
    "handle_list_todos",
    "handle_patch_todo",
    "handle_toggle_todo",
    "handle_update_todo",
]
