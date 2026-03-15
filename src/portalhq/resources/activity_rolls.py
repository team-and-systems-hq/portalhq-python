from __future__ import annotations

from typing import Any

from ..pagination import PaginatedIterator
from .base import BaseResource


class ActivityRollsResource(BaseResource):
    """Activity rolls and schedule.

    Endpoints::

        GET /api/v1/activity-rolls/
        GET /api/v1/activity-rolls/{id}/
        GET /api/v1/activity-rolls/schedule/
    """

    def list(self, **params: Any) -> PaginatedIterator:
        return self._list("api/v1/activity-rolls/", params=params)

    def get(self, roll_id: str) -> dict[str, Any]:
        return self._get(f"api/v1/activity-rolls/{roll_id}/")

    def get_schedule(self, **params: Any) -> dict[str, Any]:
        return self._get("api/v1/activity-rolls/schedule/", params=params)
