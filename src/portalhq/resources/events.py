from __future__ import annotations

from typing import Any

from ..pagination import PaginatedIterator
from .base import BaseResource


class EventsResource(BaseResource):
    """Events, categories, locations, types, cost centres, approval groups,
    expenditure codes, and occurrences.

    Endpoints::

        # Events
        GET/POST   /events/api/event/
        GET/PUT/PATCH/DELETE /events/api/event/{id}/

        # Cost Centres
        GET/POST   /events/api/cost-centres/
        GET/PUT/PATCH/DELETE /events/api/cost-centres/{id}/

        # Event Approval Groups
        GET/POST   /events/api/event-approval-groups/
        GET/PUT/PATCH/DELETE /events/api/event-approval-groups/{id}/

        # Event Categories
        GET/POST   /events/api/event-categories/
        GET/PUT/PATCH/DELETE /events/api/event-categories/{id}/

        # Event Locations
        GET/POST   /events/api/event-locations/
        GET/PUT/PATCH/DELETE /events/api/event-locations/{id}/

        # Event Types
        GET/POST   /events/api/event-types/
        GET/PUT/PATCH/DELETE /events/api/event-types/{id}/

        # Expenditure Codes
        GET/POST   /events/api/expenditure-codes/
        GET/PUT/PATCH/DELETE /events/api/expenditure-codes/{id}/

        # Event Occurrences
        GET /events/api/event-occurrences/
    """

    # -- Events --

    def list(self, **params: Any) -> PaginatedIterator:
        return self._list("events/api/event/", params=params)

    def get(self, event_id: str) -> dict[str, Any]:
        return self._get(f"events/api/event/{event_id}/")

    def create(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("events/api/event/", data=data)

    def update(self, event_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(f"events/api/event/{event_id}/", data=data)

    def partial_update(self, event_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._patch(f"events/api/event/{event_id}/", data=data)

    def delete(self, event_id: str) -> None:
        self._delete(f"events/api/event/{event_id}/")

    # -- Cost Centres --

    def list_cost_centres(self, **params: Any) -> PaginatedIterator:
        return self._list("events/api/cost-centres/", params=params)

    def get_cost_centre(self, cost_centre_id: str) -> dict[str, Any]:
        return self._get(f"events/api/cost-centres/{cost_centre_id}/")

    def create_cost_centre(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("events/api/cost-centres/", data=data)

    def update_cost_centre(self, cost_centre_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(f"events/api/cost-centres/{cost_centre_id}/", data=data)

    def partial_update_cost_centre(self, cost_centre_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._patch(f"events/api/cost-centres/{cost_centre_id}/", data=data)

    def delete_cost_centre(self, cost_centre_id: str) -> None:
        self._delete(f"events/api/cost-centres/{cost_centre_id}/")

    # -- Event Approval Groups --

    def list_approval_groups(self, **params: Any) -> PaginatedIterator:
        return self._list("events/api/event-approval-groups/", params=params)

    def get_approval_group(self, group_id: str) -> dict[str, Any]:
        return self._get(f"events/api/event-approval-groups/{group_id}/")

    def create_approval_group(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("events/api/event-approval-groups/", data=data)

    def update_approval_group(self, group_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(f"events/api/event-approval-groups/{group_id}/", data=data)

    def partial_update_approval_group(self, group_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._patch(f"events/api/event-approval-groups/{group_id}/", data=data)

    def delete_approval_group(self, group_id: str) -> None:
        self._delete(f"events/api/event-approval-groups/{group_id}/")

    # -- Event Categories --

    def list_categories(self, **params: Any) -> PaginatedIterator:
        return self._list("events/api/event-categories/", params=params)

    def get_category(self, category_id: str) -> dict[str, Any]:
        return self._get(f"events/api/event-categories/{category_id}/")

    def create_category(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("events/api/event-categories/", data=data)

    def update_category(self, category_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(f"events/api/event-categories/{category_id}/", data=data)

    def partial_update_category(self, category_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._patch(f"events/api/event-categories/{category_id}/", data=data)

    def delete_category(self, category_id: str) -> None:
        self._delete(f"events/api/event-categories/{category_id}/")

    # -- Event Locations --

    def list_locations(self, **params: Any) -> PaginatedIterator:
        return self._list("events/api/event-locations/", params=params)

    def get_location(self, location_id: str) -> dict[str, Any]:
        return self._get(f"events/api/event-locations/{location_id}/")

    def create_location(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("events/api/event-locations/", data=data)

    def update_location(self, location_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(f"events/api/event-locations/{location_id}/", data=data)

    def partial_update_location(self, location_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._patch(f"events/api/event-locations/{location_id}/", data=data)

    def delete_location(self, location_id: str) -> None:
        self._delete(f"events/api/event-locations/{location_id}/")

    # -- Event Types --

    def list_types(self, **params: Any) -> PaginatedIterator:
        return self._list("events/api/event-types/", params=params)

    def get_type(self, type_id: str) -> dict[str, Any]:
        return self._get(f"events/api/event-types/{type_id}/")

    def create_type(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("events/api/event-types/", data=data)

    def update_type(self, type_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(f"events/api/event-types/{type_id}/", data=data)

    def partial_update_type(self, type_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._patch(f"events/api/event-types/{type_id}/", data=data)

    def delete_type(self, type_id: str) -> None:
        self._delete(f"events/api/event-types/{type_id}/")

    # -- Expenditure Codes --

    def list_expenditure_codes(self, **params: Any) -> PaginatedIterator:
        return self._list("events/api/expenditure-codes/", params=params)

    def get_expenditure_code(self, code_id: str) -> dict[str, Any]:
        return self._get(f"events/api/expenditure-codes/{code_id}/")

    def create_expenditure_code(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("events/api/expenditure-codes/", data=data)

    def update_expenditure_code(self, code_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(f"events/api/expenditure-codes/{code_id}/", data=data)

    def partial_update_expenditure_code(self, code_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._patch(f"events/api/expenditure-codes/{code_id}/", data=data)

    def delete_expenditure_code(self, code_id: str) -> None:
        self._delete(f"events/api/expenditure-codes/{code_id}/")

    # -- Event Occurrences --

    def list_occurrences(self, **params: Any) -> PaginatedIterator:
        return self._list("events/api/event-occurrences/", params=params)
