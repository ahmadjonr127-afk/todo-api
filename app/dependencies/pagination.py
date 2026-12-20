from typing import Annotated

from fastapi import Depends, Query


class PaginationParams:
    """Pagination query parameters shared across list endpoints."""

    def __init__(
        self,
        page: int = Query(
            default=1,
            ge=1,
            description="Sahifa raqami (1 dan boshlanadi)",
        ),
        limit: int = Query(
            default=10,
            ge=1,
            le=100,
            description="Bir sahifadagi elementlar soni (1-100)",
        ),
    ) -> None:
        self.page = page
        self.limit = limit

    @property
    def offset(self) -> int:
        """Calculate zero-based slice offset."""
        return (self.page - 1) * self.limit


PaginationDep = Annotated[PaginationParams, Depends(PaginationParams)]
