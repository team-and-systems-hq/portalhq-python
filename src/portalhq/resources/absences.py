from __future__ import annotations

from typing import Any

from ..pagination import PaginatedIterator
from .base import BaseResource


class AbsencesResource(BaseResource):
    """Student absences and absence categories.

    Endpoints::

        GET    /absences/api/student-absence-categories/
        GET    /absences/api/student-absence-categories/{id}/
        GET    /absences/api/student-absences/
        POST   /absences/api/student-absences/
        GET    /absences/api/student-absences/{id}/
        PUT    /absences/api/student-absences/{id}/
        PATCH  /absences/api/student-absences/{id}/
        DELETE /absences/api/student-absences/{id}/
        PUT    /absences/api/student-absences-by-sis/{sis_id}/
        PATCH  /absences/api/student-absences-by-sis/{sis_id}/
    """

    # -- Absence Categories --

    def list_categories(self, **params: Any) -> PaginatedIterator:
        return self._list("absences/api/student-absence-categories/", params=params)

    def get_category(self, category_id: str) -> dict[str, Any]:
        return self._get(f"absences/api/student-absence-categories/{category_id}/")

    # -- Student Absences --

    def list(self, **params: Any) -> PaginatedIterator:
        return self._list("absences/api/student-absences/", params=params)

    def get(self, absence_id: str) -> dict[str, Any]:
        return self._get(f"absences/api/student-absences/{absence_id}/")

    def create(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("absences/api/student-absences/", data=data)

    def update(self, absence_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(f"absences/api/student-absences/{absence_id}/", data=data)

    def partial_update(self, absence_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._patch(f"absences/api/student-absences/{absence_id}/", data=data)

    def delete(self, absence_id: str) -> None:
        self._delete(f"absences/api/student-absences/{absence_id}/")

    # -- Student Absences by SIS ID --

    def update_by_sis(self, sis_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(f"absences/api/student-absences-by-sis/{sis_id}/", data=data)

    def partial_update_by_sis(self, sis_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._patch(f"absences/api/student-absences-by-sis/{sis_id}/", data=data)
