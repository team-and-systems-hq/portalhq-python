from __future__ import annotations

from typing import Any

from ..pagination import PaginatedIterator
from .base import BaseResource


class FixturesResource(BaseResource):
    """Activities, activity categories/groups, fixture sessions, student
    activities, teams, venues, time slots, rolls, and schools.

    Endpoints::

        # Activities
        GET  /fixtures/api/activities/
        GET  /fixtures/api/activities/{id}/
        POST /fixtures/api/import-activity/
        PUT  /fixtures/api/import-activity/{id}/
        PATCH /fixtures/api/import-activity/{id}/

        # Activity Categories
        GET/POST  /fixtures/api/activity-categories/
        GET/PUT/PATCH /fixtures/api/activity-categories/{id}/

        # Activity Groups
        GET/POST  /fixtures/api/activity-groups/
        GET/PUT/PATCH /fixtures/api/activity-groups/{id}/
        POST /fixtures/activities/api/activity-groups/assign-team/
        GET  /fixtures/activities/api/get_teams/

        # Attendance
        GET /fixtures/api/attendance/
        GET /fixtures/api/attendance/{id}/

        # Fixture Sessions
        GET/POST  /fixtures/api/fixture-sessions/
        GET/PUT/PATCH/DELETE /fixtures/api/fixture-sessions/{id}/
        POST /fixtures/api/fixture-sessions/delete-staff-sessions/
        POST /fixtures/api/fixture-sessions/fixed-time-sessions/
        POST /fixtures/api/fixture-sessions/rotating-sessions/
        POST /fixtures/api/fixture-sessions/single-session/
        POST /fixtures/api/fixture-sessions/update-status/
        POST /fixtures/api/fixture-sessions/{id}/delete-student-sessions/
        PATCH /fixtures/api/fixture-sessions/{id}/update-times/

        # Student Activities
        GET/POST  /fixtures/api/student-activities/
        GET/PUT/PATCH/DELETE /fixtures/api/student-activities/{id}/
        GET /fixtures/api/student-activities/data/
        GET /fixtures/api/student-activities/data/{id}/
        POST /fixtures/api/import-student-activities/

        # Teams
        GET/POST  /fixtures/api/teams/
        GET/PUT/PATCH/DELETE /fixtures/api/teams/{id}/
        POST /fixtures/teams/api/v1/sis-teams-import/

        # Venues
        GET/POST  /fixtures/api/venues/
        GET/PUT/PATCH/DELETE /fixtures/api/venues/{id}/

        # Venue Categories
        GET/POST  /fixtures/api/venue-categories/
        GET/PUT/PATCH/DELETE /fixtures/api/venue-categories/{id}/

        # Time Slots / Rolls / Schools
        GET /fixtures/api/time-slots/
        GET /fixtures/api/time-slots/{id}/
        GET /fixtures/api/rolls/
        GET /fixtures/api/rolls/{id}/
        GET /fixtures/api/schools/
        GET /fixtures/api/schools/{id}/
    """

    # -- Activities --

    def list_activities(self, **params: Any) -> PaginatedIterator:
        return self._list("fixtures/api/activities/", params=params)

    def get_activity(self, activity_id: str) -> dict[str, Any]:
        return self._get(f"fixtures/api/activities/{activity_id}/")

    def import_activity(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("fixtures/api/import-activity/", data=data)

    def update_import_activity(self, activity_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(f"fixtures/api/import-activity/{activity_id}/", data=data)

    def partial_update_import_activity(self, activity_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._patch(f"fixtures/api/import-activity/{activity_id}/", data=data)

    # -- Activity Categories --

    def list_activity_categories(self, **params: Any) -> PaginatedIterator:
        return self._list("fixtures/api/activity-categories/", params=params)

    def get_activity_category(self, category_id: str) -> dict[str, Any]:
        return self._get(f"fixtures/api/activity-categories/{category_id}/")

    def create_activity_category(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("fixtures/api/activity-categories/", data=data)

    def update_activity_category(self, category_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(f"fixtures/api/activity-categories/{category_id}/", data=data)

    def partial_update_activity_category(self, category_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._patch(f"fixtures/api/activity-categories/{category_id}/", data=data)

    # -- Activity Groups --

    def list_activity_groups(self, **params: Any) -> PaginatedIterator:
        return self._list("fixtures/api/activity-groups/", params=params)

    def get_activity_group(self, group_id: str) -> dict[str, Any]:
        return self._get(f"fixtures/api/activity-groups/{group_id}/")

    def create_activity_group(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("fixtures/api/activity-groups/", data=data)

    def update_activity_group(self, group_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(f"fixtures/api/activity-groups/{group_id}/", data=data)

    def partial_update_activity_group(self, group_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._patch(f"fixtures/api/activity-groups/{group_id}/", data=data)

    def assign_team_to_group(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("fixtures/activities/api/activity-groups/assign-team/", data=data)

    def get_teams_for_activities(self, **params: Any) -> dict[str, Any]:
        return self._get("fixtures/activities/api/get_teams/", params=params)

    # -- Attendance --

    def list_attendance(self, **params: Any) -> PaginatedIterator:
        return self._list("fixtures/api/attendance/", params=params)

    def get_attendance(self, attendance_id: str) -> dict[str, Any]:
        return self._get(f"fixtures/api/attendance/{attendance_id}/")

    # -- Fixture Sessions --

    def list_sessions(self, **params: Any) -> PaginatedIterator:
        return self._list("fixtures/api/fixture-sessions/", params=params)

    def get_session(self, session_id: str) -> dict[str, Any]:
        return self._get(f"fixtures/api/fixture-sessions/{session_id}/")

    def create_session(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("fixtures/api/fixture-sessions/", data=data)

    def update_session(self, session_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(f"fixtures/api/fixture-sessions/{session_id}/", data=data)

    def partial_update_session(self, session_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._patch(f"fixtures/api/fixture-sessions/{session_id}/", data=data)

    def delete_session(self, session_id: str) -> None:
        self._delete(f"fixtures/api/fixture-sessions/{session_id}/")

    def delete_staff_sessions(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("fixtures/api/fixture-sessions/delete-staff-sessions/", data=data)

    def create_fixed_time_sessions(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("fixtures/api/fixture-sessions/fixed-time-sessions/", data=data)

    def create_rotating_sessions(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("fixtures/api/fixture-sessions/rotating-sessions/", data=data)

    def create_single_session(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("fixtures/api/fixture-sessions/single-session/", data=data)

    def update_session_status(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("fixtures/api/fixture-sessions/update-status/", data=data)

    def delete_student_sessions(self, session_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._post(f"fixtures/api/fixture-sessions/{session_id}/delete-student-sessions/", data=data)

    def update_session_times(self, session_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._patch(f"fixtures/api/fixture-sessions/{session_id}/update-times/", data=data)

    # -- Student Activities --

    def list_student_activities(self, **params: Any) -> PaginatedIterator:
        return self._list("fixtures/api/student-activities/", params=params)

    def get_student_activity(self, student_activity_id: str) -> dict[str, Any]:
        return self._get(f"fixtures/api/student-activities/{student_activity_id}/")

    def create_student_activity(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("fixtures/api/student-activities/", data=data)

    def update_student_activity(self, student_activity_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(f"fixtures/api/student-activities/{student_activity_id}/", data=data)

    def partial_update_student_activity(self, student_activity_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._patch(f"fixtures/api/student-activities/{student_activity_id}/", data=data)

    def delete_student_activity(self, student_activity_id: str) -> None:
        self._delete(f"fixtures/api/student-activities/{student_activity_id}/")

    def list_student_activities_data(self, **params: Any) -> PaginatedIterator:
        return self._list("fixtures/api/student-activities/data/", params=params)

    def get_student_activity_data(self, data_id: str) -> dict[str, Any]:
        return self._get(f"fixtures/api/student-activities/data/{data_id}/")

    def import_student_activities(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("fixtures/api/import-student-activities/", data=data)

    # -- Teams --

    def list_teams(self, **params: Any) -> PaginatedIterator:
        return self._list("fixtures/api/teams/", params=params)

    def get_team(self, team_id: str) -> dict[str, Any]:
        return self._get(f"fixtures/api/teams/{team_id}/")

    def create_team(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("fixtures/api/teams/", data=data)

    def update_team(self, team_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(f"fixtures/api/teams/{team_id}/", data=data)

    def partial_update_team(self, team_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._patch(f"fixtures/api/teams/{team_id}/", data=data)

    def delete_team(self, team_id: str) -> None:
        self._delete(f"fixtures/api/teams/{team_id}/")

    def import_sis_teams(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("fixtures/teams/api/v1/sis-teams-import/", data=data)

    # -- Venues --

    def list_venues(self, **params: Any) -> PaginatedIterator:
        return self._list("fixtures/api/venues/", params=params)

    def get_venue(self, venue_id: str) -> dict[str, Any]:
        return self._get(f"fixtures/api/venues/{venue_id}/")

    def create_venue(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("fixtures/api/venues/", data=data)

    def update_venue(self, venue_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(f"fixtures/api/venues/{venue_id}/", data=data)

    def partial_update_venue(self, venue_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._patch(f"fixtures/api/venues/{venue_id}/", data=data)

    def delete_venue(self, venue_id: str) -> None:
        self._delete(f"fixtures/api/venues/{venue_id}/")

    # -- Venue Categories --

    def list_venue_categories(self, **params: Any) -> PaginatedIterator:
        return self._list("fixtures/api/venue-categories/", params=params)

    def get_venue_category(self, category_id: str) -> dict[str, Any]:
        return self._get(f"fixtures/api/venue-categories/{category_id}/")

    def create_venue_category(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("fixtures/api/venue-categories/", data=data)

    def update_venue_category(self, category_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(f"fixtures/api/venue-categories/{category_id}/", data=data)

    def partial_update_venue_category(self, category_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._patch(f"fixtures/api/venue-categories/{category_id}/", data=data)

    def delete_venue_category(self, category_id: str) -> None:
        self._delete(f"fixtures/api/venue-categories/{category_id}/")

    # -- Time Slots --

    def list_time_slots(self, **params: Any) -> PaginatedIterator:
        return self._list("fixtures/api/time-slots/", params=params)

    def get_time_slot(self, slot_id: str) -> dict[str, Any]:
        return self._get(f"fixtures/api/time-slots/{slot_id}/")

    # -- Rolls --

    def list_rolls(self, **params: Any) -> PaginatedIterator:
        return self._list("fixtures/api/rolls/", params=params)

    def get_roll(self, roll_id: str) -> dict[str, Any]:
        return self._get(f"fixtures/api/rolls/{roll_id}/")

    # -- Schools --

    def list_schools(self, **params: Any) -> PaginatedIterator:
        return self._list("fixtures/api/schools/", params=params)

    def get_school(self, school_id: str) -> dict[str, Any]:
        return self._get(f"fixtures/api/schools/{school_id}/")
