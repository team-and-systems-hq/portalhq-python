from __future__ import annotations

from typing import Any

from ..pagination import PaginatedIterator
from .base import BaseResource


class LinksResource(BaseResource):
    """Links management.

    Endpoints::

        GET /api/v1/links/
        GET /api/v1/links/{id}/
        GET /api/v1/links/categorised/
        GET /api/v1/links/category-list/
    """

    def list(self, **params: Any) -> PaginatedIterator:
        return self._list("api/v1/links/", params=params)

    def get(self, link_id: str) -> dict[str, Any]:
        return self._get(f"api/v1/links/{link_id}/")

    def get_categorised(self, **params: Any) -> dict[str, Any]:
        return self._get("api/v1/links/categorised/", params=params)

    def get_category_list(self, **params: Any) -> dict[str, Any]:
        return self._get("api/v1/links/category-list/", params=params)
