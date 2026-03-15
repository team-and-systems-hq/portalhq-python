from __future__ import annotations

from typing import Any

from ..pagination import PaginatedIterator
from .base import BaseResource


class MembersResource(BaseResource):
    """Members, students, parents, staff, student flags, and associations.

    Endpoints::

        # Members v1
        GET /members/api/members/
        GET /members/api/members/{id}/

        # Students v1
        GET /members/api/students/
        GET /members/api/students/{member}/

        # Members v2
        GET/POST  /members/api/v2/members/
        GET/PUT/DELETE /members/api/v2/members/{id}/

        # Students v2
        GET/POST  /members/api/v2/students/
        GET/PUT/DELETE /members/api/v2/students/{member}/

        # Parents v2
        GET/POST  /members/api/v2/parents/
        GET/PUT/DELETE /members/api/v2/parents/{member}/

        # Staffs v2
        GET/POST  /members/api/v2/staffs/
        GET/PUT/DELETE /members/api/v2/staffs/{member}/

        # Student Flags
        GET/POST  /members/api/v1/student-flags/
        GET/PUT/DELETE /members/api/v1/student-flags/{id}/

        # Student Flag Associations
        GET/POST  /members/api/v1/student-flag-associations/
        DELETE /members/api/v1/student-flag-associations/{member}/{student_id}/

        # Student Parents
        GET/POST /members/api/v1/student-parents/
    """

    # -- Members v1 --

    def list(self, **params: Any) -> PaginatedIterator:
        return self._list("members/api/members/", params=params)

    def get(self, member_id: str) -> dict[str, Any]:
        return self._get(f"members/api/members/{member_id}/")

    # -- Students v1 --

    def list_students(self, **params: Any) -> PaginatedIterator:
        return self._list("members/api/students/", params=params)

    def get_student(self, member: str) -> dict[str, Any]:
        return self._get(f"members/api/students/{member}/")

    # -- Members v2 --

    def list_v2(self, **params: Any) -> PaginatedIterator:
        return self._list("members/api/v2/members/", params=params)

    def get_v2(self, member_id: str) -> dict[str, Any]:
        return self._get(f"members/api/v2/members/{member_id}/")

    def create_v2(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("members/api/v2/members/", data=data)

    def update_v2(self, member_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(f"members/api/v2/members/{member_id}/", data=data)

    def delete_v2(self, member_id: str) -> None:
        self._delete(f"members/api/v2/members/{member_id}/")

    # -- Students v2 --

    def list_students_v2(self, **params: Any) -> PaginatedIterator:
        return self._list("members/api/v2/students/", params=params)

    def get_student_v2(self, member: str) -> dict[str, Any]:
        return self._get(f"members/api/v2/students/{member}/")

    def create_student_v2(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("members/api/v2/students/", data=data)

    def update_student_v2(self, member: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(f"members/api/v2/students/{member}/", data=data)

    def delete_student_v2(self, member: str) -> None:
        self._delete(f"members/api/v2/students/{member}/")

    # -- Parents v2 --

    def list_parents(self, **params: Any) -> PaginatedIterator:
        return self._list("members/api/v2/parents/", params=params)

    def get_parent(self, member: str) -> dict[str, Any]:
        return self._get(f"members/api/v2/parents/{member}/")

    def create_parent(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("members/api/v2/parents/", data=data)

    def update_parent(self, member: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(f"members/api/v2/parents/{member}/", data=data)

    def delete_parent(self, member: str) -> None:
        self._delete(f"members/api/v2/parents/{member}/")

    # -- Staffs v2 --

    def list_staffs(self, **params: Any) -> PaginatedIterator:
        return self._list("members/api/v2/staffs/", params=params)

    def get_staff(self, member: str) -> dict[str, Any]:
        return self._get(f"members/api/v2/staffs/{member}/")

    def create_staff(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("members/api/v2/staffs/", data=data)

    def update_staff(self, member: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(f"members/api/v2/staffs/{member}/", data=data)

    def delete_staff(self, member: str) -> None:
        self._delete(f"members/api/v2/staffs/{member}/")

    # -- Student Flags --

    def list_student_flags(self, **params: Any) -> PaginatedIterator:
        return self._list("members/api/v1/student-flags/", params=params)

    def get_student_flag(self, flag_id: str) -> dict[str, Any]:
        return self._get(f"members/api/v1/student-flags/{flag_id}/")

    def create_student_flag(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("members/api/v1/student-flags/", data=data)

    def update_student_flag(self, flag_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(f"members/api/v1/student-flags/{flag_id}/", data=data)

    def delete_student_flag(self, flag_id: str) -> None:
        self._delete(f"members/api/v1/student-flags/{flag_id}/")

    # -- Student Flag Associations --

    def list_student_flag_associations(self, **params: Any) -> PaginatedIterator:
        return self._list("members/api/v1/student-flag-associations/", params=params)

    def create_student_flag_association(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("members/api/v1/student-flag-associations/", data=data)

    def delete_student_flag_association(self, member: str, student_id: str) -> None:
        self._delete(f"members/api/v1/student-flag-associations/{member}/{student_id}/")

    # -- Student Parents --

    def list_student_parents(self, **params: Any) -> PaginatedIterator:
        return self._list("members/api/v1/student-parents/", params=params)

    def create_student_parent(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("members/api/v1/student-parents/", data=data)
