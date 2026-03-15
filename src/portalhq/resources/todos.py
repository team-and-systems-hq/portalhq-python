from __future__ import annotations

from typing import Any

from ..pagination import PaginatedIterator
from .base import BaseResource


class TodosResource(BaseResource):
    """Todo management.

    Endpoints::

        GET    /api/v1/todos/
        POST   /api/v1/todos/
        GET    /api/v1/todos/{id}/
        PUT    /api/v1/todos/{id}/
        PATCH  /api/v1/todos/{id}/
        DELETE /api/v1/todos/{id}/
        GET    /api/v1/todos/parent-student/
    """

    def list(self, **params: Any) -> PaginatedIterator:
        return self._list("api/v1/todos/", params=params)

    def get(self, todo_id: str) -> dict[str, Any]:
        return self._get(f"api/v1/todos/{todo_id}/")

    def create(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("api/v1/todos/", data=data)

    def update(self, todo_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(f"api/v1/todos/{todo_id}/", data=data)

    def partial_update(self, todo_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._patch(f"api/v1/todos/{todo_id}/", data=data)

    def delete(self, todo_id: str) -> None:
        self._delete(f"api/v1/todos/{todo_id}/")

    def get_parent_student(self, **params: Any) -> dict[str, Any]:
        return self._get("api/v1/todos/parent-student/", params=params)
