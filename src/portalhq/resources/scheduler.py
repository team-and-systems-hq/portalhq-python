from __future__ import annotations

from typing import Any

from ..pagination import PaginatedIterator
from .base import BaseResource


class SchedulerResource(BaseResource):
    """Scheduler, break times, and configuration.

    Endpoints::

        GET /api/v1/scheduler/
        GET /api/v1/scheduler/{id}/
        GET /api/v1/scheduler/config/

        GET/POST  /api/v1/scheduler/break-times/
        GET/PUT/PATCH/DELETE /api/v1/scheduler/break-times/{id}/
        POST /api/v1/scheduler/break-times/create-staff-break/
        DELETE /api/v1/scheduler/break-times/{id}/delete-break/
    """

    # -- Scheduler --

    def list(self, **params: Any) -> PaginatedIterator:
        return self._list("api/v1/scheduler/", params=params)

    def get(self, scheduler_id: str) -> dict[str, Any]:
        return self._get(f"api/v1/scheduler/{scheduler_id}/")

    def get_config(self, **params: Any) -> dict[str, Any]:
        return self._get("api/v1/scheduler/config/", params=params)

    # -- Break Times --

    def list_break_times(self, **params: Any) -> PaginatedIterator:
        return self._list("api/v1/scheduler/break-times/", params=params)

    def get_break_time(self, break_id: str) -> dict[str, Any]:
        return self._get(f"api/v1/scheduler/break-times/{break_id}/")

    def create_break_time(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("api/v1/scheduler/break-times/", data=data)

    def update_break_time(self, break_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(f"api/v1/scheduler/break-times/{break_id}/", data=data)

    def partial_update_break_time(self, break_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._patch(f"api/v1/scheduler/break-times/{break_id}/", data=data)

    def delete_break_time(self, break_id: str) -> None:
        self._delete(f"api/v1/scheduler/break-times/{break_id}/")

    def create_staff_break(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("api/v1/scheduler/break-times/create-staff-break/", data=data)

    def delete_break(self, break_id: str) -> None:
        self._delete(f"api/v1/scheduler/break-times/{break_id}/delete-break/")
