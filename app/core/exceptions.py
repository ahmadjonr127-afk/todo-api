class AppError(Exception):
    """Base application exception."""

    def __init__(self, message: str, status_code: int = 400) -> None:
        self.message = message
        self.status_code = status_code
        super().__init__(message)


class TodoNotFoundError(AppError):
    """Raised when a todo item with the given ID does not exist."""

    def __init__(self, todo_id: int) -> None:
        self.todo_id = todo_id
        super().__init__(
            message=f"ID={todo_id} bo'lgan vazifa topilmadi",
            status_code=404,
        )
