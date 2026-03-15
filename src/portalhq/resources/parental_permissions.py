from __future__ import annotations

from typing import Any

from ..pagination import PaginatedIterator
from .base import BaseResource


class ParentalPermissionsResource(BaseResource):
    """Parental permission categories and permissions.

    Endpoints::

        # Categories
        GET /fixtures/parental-permissions/api/parental-permission-categories/
        GET /fixtures/parental-permissions/api/parental-permission-categories/{id}/

        # Permissions
        GET/POST  /fixtures/parental-permissions/api/parental-permissions/
        GET/PUT/PATCH/DELETE /fixtures/parental-permissions/api/parental-permissions/{id}/
    """

    # -- Categories --

    def list_categories(self, **params: Any) -> PaginatedIterator:
        return self._list(
            "fixtures/parental-permissions/api/parental-permission-categories/",
            params=params,
        )

    def get_category(self, category_id: str) -> dict[str, Any]:
        return self._get(
            f"fixtures/parental-permissions/api/parental-permission-categories/{category_id}/"
        )

    # -- Permissions --

    def list(self, **params: Any) -> PaginatedIterator:
        return self._list(
            "fixtures/parental-permissions/api/parental-permissions/",
            params=params,
        )

    def get(self, permission_id: str) -> dict[str, Any]:
        return self._get(
            f"fixtures/parental-permissions/api/parental-permissions/{permission_id}/"
        )

    def create(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post(
            "fixtures/parental-permissions/api/parental-permissions/",
            data=data,
        )

    def update(self, permission_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(
            f"fixtures/parental-permissions/api/parental-permissions/{permission_id}/",
            data=data,
        )

    def partial_update(self, permission_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._patch(
            f"fixtures/parental-permissions/api/parental-permissions/{permission_id}/",
            data=data,
        )

    def delete(self, permission_id: str) -> None:
        self._delete(
            f"fixtures/parental-permissions/api/parental-permissions/{permission_id}/"
        )
