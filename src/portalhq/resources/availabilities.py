from __future__ import annotations

from typing import Any

from ..pagination import PaginatedIterator
from .base import BaseResource


class AvailabilitiesResource(BaseResource):
    """Staff availabilities and schedule dates.

    Endpoints::

        GET /api/v1/availabilities/
        GET /api/v1/availabilities/{id}/
        GET /api/v1/availabilities/staff-schedule-dates/
    """

    def list(self, **params: Any) -> PaginatedIterator:
        return self._list("api/v1/availabilities/", params=params)

    def get(self, availability_id: str) -> dict[str, Any]:
        return self._get(f"api/v1/availabilities/{availability_id}/")

    def get_staff_schedule_dates(self, **params: Any) -> dict[str, Any]:
        return self._get("api/v1/availabilities/staff-schedule-dates/", params=params)
