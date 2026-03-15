from __future__ import annotations

from typing import Any

from ..pagination import PaginatedIterator
from .base import BaseResource


class ReportsResource(BaseResource):
    """Academic report periods and student academic reports.

    Endpoints::

        # Academic Report Periods
        GET/POST  /api/v1/reports/academic-report-periods/
        GET/PUT/PATCH/DELETE /api/v1/reports/academic-report-periods/{id}/

        # Student Academic Reports
        GET/POST  /api/v1/reports/student-academic-reports/
        GET/PUT/PATCH/DELETE /api/v1/reports/student-academic-reports/{id}/
        GET /api/v1/reports/student-academic-reports/{id}/download/
    """

    # -- Academic Report Periods --

    def list_periods(self, **params: Any) -> PaginatedIterator:
        return self._list("api/v1/reports/academic-report-periods/", params=params)

    def get_period(self, period_id: str) -> dict[str, Any]:
        return self._get(f"api/v1/reports/academic-report-periods/{period_id}/")

    def create_period(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("api/v1/reports/academic-report-periods/", data=data)

    def update_period(self, period_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(f"api/v1/reports/academic-report-periods/{period_id}/", data=data)

    def partial_update_period(self, period_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._patch(f"api/v1/reports/academic-report-periods/{period_id}/", data=data)

    def delete_period(self, period_id: str) -> None:
        self._delete(f"api/v1/reports/academic-report-periods/{period_id}/")

    # -- Student Academic Reports --

    def list_reports(self, **params: Any) -> PaginatedIterator:
        return self._list("api/v1/reports/student-academic-reports/", params=params)

    def get_report(self, report_id: str) -> dict[str, Any]:
        return self._get(f"api/v1/reports/student-academic-reports/{report_id}/")

    def create_report(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("api/v1/reports/student-academic-reports/", data=data)

    def update_report(self, report_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(f"api/v1/reports/student-academic-reports/{report_id}/", data=data)

    def partial_update_report(self, report_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._patch(f"api/v1/reports/student-academic-reports/{report_id}/", data=data)

    def delete_report(self, report_id: str) -> None:
        self._delete(f"api/v1/reports/student-academic-reports/{report_id}/")

    def download_report(self, report_id: str) -> bytes:
        response = self._http.get(f"api/v1/reports/student-academic-reports/{report_id}/download/")
        return response.content
