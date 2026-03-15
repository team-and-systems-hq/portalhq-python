from __future__ import annotations

from typing import Any

from ..pagination import PaginatedIterator
from .base import BaseResource


class CampusesResource(BaseResource):
    """Campus management.

    Endpoints::

        GET    /api/v1/campuses/
        POST   /api/v1/campuses/
        GET    /api/v1/campuses/{id}/
        PUT    /api/v1/campuses/{id}/
        PATCH  /api/v1/campuses/{id}/
        DELETE /api/v1/campuses/{id}/
    """

    def list(self, **params: Any) -> PaginatedIterator:
        return self._list("api/v1/campuses/", params=params)

    def get(self, campus_id: str) -> dict[str, Any]:
        return self._get(f"api/v1/campuses/{campus_id}/")

    def create(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("api/v1/campuses/", data=data)

    def update(self, campus_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(f"api/v1/campuses/{campus_id}/", data=data)

    def partial_update(self, campus_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._patch(f"api/v1/campuses/{campus_id}/", data=data)

    def delete(self, campus_id: str) -> None:
        self._delete(f"api/v1/campuses/{campus_id}/")
