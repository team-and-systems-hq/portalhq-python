from __future__ import annotations

from typing import Any

from ..pagination import PaginatedIterator
from .base import BaseResource


class MedicalResource(BaseResource):
    """Medical conditions management.

    Endpoints::

        GET    /medical/api/medical-conditions/
        POST   /medical/api/medical-conditions/
        GET    /medical/api/medical-conditions/{id}/
        PUT    /medical/api/medical-conditions/{id}/
        PATCH  /medical/api/medical-conditions/{id}/
        DELETE /medical/api/medical-conditions/{id}/
    """

    def list(self, **params: Any) -> PaginatedIterator:
        return self._list("medical/api/medical-conditions/", params=params)

    def get(self, condition_id: str) -> dict[str, Any]:
        return self._get(f"medical/api/medical-conditions/{condition_id}/")

    def create(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("medical/api/medical-conditions/", data=data)

    def update(self, condition_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(f"medical/api/medical-conditions/{condition_id}/", data=data)

    def partial_update(self, condition_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._patch(f"medical/api/medical-conditions/{condition_id}/", data=data)

    def delete(self, condition_id: str) -> None:
        self._delete(f"medical/api/medical-conditions/{condition_id}/")
