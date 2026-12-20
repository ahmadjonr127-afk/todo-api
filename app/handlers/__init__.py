"""Application request and exception handlers."""

from app.handlers.error_handlers import register_exception_handlers
from app.handlers.info import handle_get_info, handle_health_check
from app.handlers.todos import (
    handle_create_todo,
    handle_delete_todo,
    handle_get_todo,
    handle_list_todos,
    handle_patch_todo,
    handle_toggle_todo,
    handle_update_todo,
)

__all__ = [
    "handle_create_todo",
    "handle_delete_todo",
    "handle_get_info",
    "handle_get_todo",
    "handle_health_check",
    "handle_list_todos",
    "handle_patch_todo",
    "handle_toggle_todo",
    "handle_update_todo",
    "register_exception_handlers",
]
