from __future__ import annotations

from typing import Any

from ..pagination import PaginatedIterator
from .base import BaseResource


class StaffActivitiesResource(BaseResource):
    """Room changes, staff absences, staff replacements, and yard duty.

    Endpoints::

        # Room Change
        GET/POST  /staff-activities/api/room-change/
        GET/PUT/PATCH/DELETE /staff-activities/api/room-change/{id}/

        # Staff Absence
        GET/POST  /staff-activities/api/staff-absence/
        GET/PUT/PATCH/DELETE /staff-activities/api/staff-absence/{id}/

        # Staff Replacement
        GET/POST  /staff-activities/api/staff-replacement/
        GET/PUT/PATCH/DELETE /staff-activities/api/staff-replacement/{id}/

        # Yard Duty
        GET/POST  /staff-activities/api/yard-duty/
        GET/PUT/PATCH/DELETE /staff-activities/api/yard-duty/{id}/
    """

    # -- Room Change --

    def list_room_changes(self, **params: Any) -> PaginatedIterator:
        return self._list("staff-activities/api/room-change/", params=params)

    def get_room_change(self, room_change_id: str) -> dict[str, Any]:
        return self._get(f"staff-activities/api/room-change/{room_change_id}/")

    def create_room_change(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("staff-activities/api/room-change/", data=data)

    def update_room_change(self, room_change_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(f"staff-activities/api/room-change/{room_change_id}/", data=data)

    def partial_update_room_change(self, room_change_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._patch(f"staff-activities/api/room-change/{room_change_id}/", data=data)

    def delete_room_change(self, room_change_id: str) -> None:
        self._delete(f"staff-activities/api/room-change/{room_change_id}/")

    # -- Staff Absence --

    def list_staff_absences(self, **params: Any) -> PaginatedIterator:
        return self._list("staff-activities/api/staff-absence/", params=params)

    def get_staff_absence(self, absence_id: str) -> dict[str, Any]:
        return self._get(f"staff-activities/api/staff-absence/{absence_id}/")

    def create_staff_absence(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("staff-activities/api/staff-absence/", data=data)

    def update_staff_absence(self, absence_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(f"staff-activities/api/staff-absence/{absence_id}/", data=data)

    def partial_update_staff_absence(self, absence_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._patch(f"staff-activities/api/staff-absence/{absence_id}/", data=data)

    def delete_staff_absence(self, absence_id: str) -> None:
        self._delete(f"staff-activities/api/staff-absence/{absence_id}/")

    # -- Staff Replacement --

    def list_staff_replacements(self, **params: Any) -> PaginatedIterator:
        return self._list("staff-activities/api/staff-replacement/", params=params)

    def get_staff_replacement(self, replacement_id: str) -> dict[str, Any]:
        return self._get(f"staff-activities/api/staff-replacement/{replacement_id}/")

    def create_staff_replacement(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("staff-activities/api/staff-replacement/", data=data)

    def update_staff_replacement(self, replacement_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(f"staff-activities/api/staff-replacement/{replacement_id}/", data=data)

    def partial_update_staff_replacement(self, replacement_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._patch(f"staff-activities/api/staff-replacement/{replacement_id}/", data=data)

    def delete_staff_replacement(self, replacement_id: str) -> None:
        self._delete(f"staff-activities/api/staff-replacement/{replacement_id}/")

    # -- Yard Duty --

    def list_yard_duties(self, **params: Any) -> PaginatedIterator:
        return self._list("staff-activities/api/yard-duty/", params=params)

    def get_yard_duty(self, duty_id: str) -> dict[str, Any]:
        return self._get(f"staff-activities/api/yard-duty/{duty_id}/")

    def create_yard_duty(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("staff-activities/api/yard-duty/", data=data)

    def update_yard_duty(self, duty_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(f"staff-activities/api/yard-duty/{duty_id}/", data=data)

    def partial_update_yard_duty(self, duty_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._patch(f"staff-activities/api/yard-duty/{duty_id}/", data=data)

    def delete_yard_duty(self, duty_id: str) -> None:
        self._delete(f"staff-activities/api/yard-duty/{duty_id}/")
