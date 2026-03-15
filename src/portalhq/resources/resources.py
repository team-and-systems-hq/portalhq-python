from __future__ import annotations

from typing import Any

from ..pagination import PaginatedIterator
from .base import BaseResource


class ResourcesResource(BaseResource):
    """Resources (documents/links shared via the portal).

    Endpoints::

        GET /api/v1/resources/
        GET /api/v1/resources/{id}/
        GET /api/v1/resources/categorised/
        GET /api/v1/resources/category-list/
    """

    def list(self, **params: Any) -> PaginatedIterator:
        return self._list("api/v1/resources/", params=params)

    def get(self, resource_id: str) -> dict[str, Any]:
        return self._get(f"api/v1/resources/{resource_id}/")

    def get_categorised(self, **params: Any) -> dict[str, Any]:
        return self._get("api/v1/resources/categorised/", params=params)

    def get_category_list(self, **params: Any) -> dict[str, Any]:
        return self._get("api/v1/resources/category-list/", params=params)
