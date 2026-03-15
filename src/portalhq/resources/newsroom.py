from __future__ import annotations

from typing import Any

from ..pagination import PaginatedIterator
from .base import BaseResource


class NewsroomResource(BaseResource):
    """Newsroom: campaigns, templates, contacts, mailing lists, sections,
    list types, custom fields, rules, and public endpoints.

    Endpoints::

        # Campaigns
        GET/POST  /newsroom/staff/campaigns/api/campaigns/
        GET/PUT/PATCH/DELETE /newsroom/staff/campaigns/api/campaigns/{id}/

        # Templates
        GET/POST  /newsroom/staff/campaigns/api/templates/
        GET/PUT/PATCH/DELETE /newsroom/staff/campaigns/api/templates/{id}/

        # Staff Contacts
        GET/POST  /newsroom/staff/contacts/api/contacts/
        GET/PUT/PATCH/DELETE /newsroom/staff/contacts/api/contacts/{id}/

        # List Contacts
        GET/POST  /newsroom/staff/lists/api/contacts/
        GET/PUT/PATCH/DELETE /newsroom/staff/lists/api/contacts/{id}/

        # Mailing Lists
        GET/POST  /newsroom/staff/lists/api/lists/
        GET/PUT/PATCH/DELETE /newsroom/staff/lists/api/lists/{id}/

        # List Types
        GET/POST  /newsroom/staff/lists/api/list-types/
        GET/PUT/PATCH/DELETE /newsroom/staff/lists/api/list-types/{id}/

        # Custom Fields
        GET/POST  /newsroom/staff/lists/api/custom-fields/
        GET/PUT/PATCH/DELETE /newsroom/staff/lists/api/custom-fields/{id}/

        # Rules
        GET/POST  /newsroom/staff/lists/api/rules/
        GET/PUT/PATCH/DELETE /newsroom/staff/lists/api/rules/{id}/

        # Sections
        GET/POST  /newsroom/staff/lists/api/sections/
        GET/PUT/PATCH/DELETE /newsroom/staff/lists/api/sections/{id}/

        # Public Issues
        GET /newsroom/public/api/issues/
        GET /newsroom/public/api/issues/{id}/

        # Public Submissions
        GET /newsroom/public/api/submissions/
        GET /newsroom/public/api/submissions/{id}/
    """

    # -- Campaigns --

    def list_campaigns(self, **params: Any) -> PaginatedIterator:
        return self._list("newsroom/staff/campaigns/api/campaigns/", params=params)

    def get_campaign(self, campaign_id: str) -> dict[str, Any]:
        return self._get(f"newsroom/staff/campaigns/api/campaigns/{campaign_id}/")

    def create_campaign(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("newsroom/staff/campaigns/api/campaigns/", data=data)

    def update_campaign(self, campaign_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(f"newsroom/staff/campaigns/api/campaigns/{campaign_id}/", data=data)

    def partial_update_campaign(self, campaign_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._patch(f"newsroom/staff/campaigns/api/campaigns/{campaign_id}/", data=data)

    def delete_campaign(self, campaign_id: str) -> None:
        self._delete(f"newsroom/staff/campaigns/api/campaigns/{campaign_id}/")

    # -- Templates --

    def list_templates(self, **params: Any) -> PaginatedIterator:
        return self._list("newsroom/staff/campaigns/api/templates/", params=params)

    def get_template(self, template_id: str) -> dict[str, Any]:
        return self._get(f"newsroom/staff/campaigns/api/templates/{template_id}/")

    def create_template(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("newsroom/staff/campaigns/api/templates/", data=data)

    def update_template(self, template_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(f"newsroom/staff/campaigns/api/templates/{template_id}/", data=data)

    def partial_update_template(self, template_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._patch(f"newsroom/staff/campaigns/api/templates/{template_id}/", data=data)

    def delete_template(self, template_id: str) -> None:
        self._delete(f"newsroom/staff/campaigns/api/templates/{template_id}/")

    # -- Staff Contacts --

    def list_staff_contacts(self, **params: Any) -> PaginatedIterator:
        return self._list("newsroom/staff/contacts/api/contacts/", params=params)

    def get_staff_contact(self, contact_id: str) -> dict[str, Any]:
        return self._get(f"newsroom/staff/contacts/api/contacts/{contact_id}/")

    def create_staff_contact(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("newsroom/staff/contacts/api/contacts/", data=data)

    def update_staff_contact(self, contact_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(f"newsroom/staff/contacts/api/contacts/{contact_id}/", data=data)

    def partial_update_staff_contact(self, contact_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._patch(f"newsroom/staff/contacts/api/contacts/{contact_id}/", data=data)

    def delete_staff_contact(self, contact_id: str) -> None:
        self._delete(f"newsroom/staff/contacts/api/contacts/{contact_id}/")

    # -- List Contacts --

    def list_contacts(self, **params: Any) -> PaginatedIterator:
        return self._list("newsroom/staff/lists/api/contacts/", params=params)

    def get_contact(self, contact_id: str) -> dict[str, Any]:
        return self._get(f"newsroom/staff/lists/api/contacts/{contact_id}/")

    def create_contact(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("newsroom/staff/lists/api/contacts/", data=data)

    def update_contact(self, contact_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(f"newsroom/staff/lists/api/contacts/{contact_id}/", data=data)

    def partial_update_contact(self, contact_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._patch(f"newsroom/staff/lists/api/contacts/{contact_id}/", data=data)

    def delete_contact(self, contact_id: str) -> None:
        self._delete(f"newsroom/staff/lists/api/contacts/{contact_id}/")

    # -- Mailing Lists --

    def list_lists(self, **params: Any) -> PaginatedIterator:
        return self._list("newsroom/staff/lists/api/lists/", params=params)

    def get_list(self, list_id: str) -> dict[str, Any]:
        return self._get(f"newsroom/staff/lists/api/lists/{list_id}/")

    def create_list(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("newsroom/staff/lists/api/lists/", data=data)

    def update_list(self, list_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(f"newsroom/staff/lists/api/lists/{list_id}/", data=data)

    def partial_update_list(self, list_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._patch(f"newsroom/staff/lists/api/lists/{list_id}/", data=data)

    def delete_list(self, list_id: str) -> None:
        self._delete(f"newsroom/staff/lists/api/lists/{list_id}/")

    # -- List Types --

    def list_list_types(self, **params: Any) -> PaginatedIterator:
        return self._list("newsroom/staff/lists/api/list-types/", params=params)

    def get_list_type(self, type_id: str) -> dict[str, Any]:
        return self._get(f"newsroom/staff/lists/api/list-types/{type_id}/")

    def create_list_type(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("newsroom/staff/lists/api/list-types/", data=data)

    def update_list_type(self, type_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(f"newsroom/staff/lists/api/list-types/{type_id}/", data=data)

    def partial_update_list_type(self, type_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._patch(f"newsroom/staff/lists/api/list-types/{type_id}/", data=data)

    def delete_list_type(self, type_id: str) -> None:
        self._delete(f"newsroom/staff/lists/api/list-types/{type_id}/")

    # -- Custom Fields --

    def list_custom_fields(self, **params: Any) -> PaginatedIterator:
        return self._list("newsroom/staff/lists/api/custom-fields/", params=params)

    def get_custom_field(self, field_id: str) -> dict[str, Any]:
        return self._get(f"newsroom/staff/lists/api/custom-fields/{field_id}/")

    def create_custom_field(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("newsroom/staff/lists/api/custom-fields/", data=data)

    def update_custom_field(self, field_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(f"newsroom/staff/lists/api/custom-fields/{field_id}/", data=data)

    def partial_update_custom_field(self, field_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._patch(f"newsroom/staff/lists/api/custom-fields/{field_id}/", data=data)

    def delete_custom_field(self, field_id: str) -> None:
        self._delete(f"newsroom/staff/lists/api/custom-fields/{field_id}/")

    # -- Rules --

    def list_rules(self, **params: Any) -> PaginatedIterator:
        return self._list("newsroom/staff/lists/api/rules/", params=params)

    def get_rule(self, rule_id: str) -> dict[str, Any]:
        return self._get(f"newsroom/staff/lists/api/rules/{rule_id}/")

    def create_rule(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("newsroom/staff/lists/api/rules/", data=data)

    def update_rule(self, rule_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(f"newsroom/staff/lists/api/rules/{rule_id}/", data=data)

    def partial_update_rule(self, rule_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._patch(f"newsroom/staff/lists/api/rules/{rule_id}/", data=data)

    def delete_rule(self, rule_id: str) -> None:
        self._delete(f"newsroom/staff/lists/api/rules/{rule_id}/")

    # -- Sections --

    def list_sections(self, **params: Any) -> PaginatedIterator:
        return self._list("newsroom/staff/lists/api/sections/", params=params)

    def get_section(self, section_id: str) -> dict[str, Any]:
        return self._get(f"newsroom/staff/lists/api/sections/{section_id}/")

    def create_section(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post("newsroom/staff/lists/api/sections/", data=data)

    def update_section(self, section_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._put(f"newsroom/staff/lists/api/sections/{section_id}/", data=data)

    def partial_update_section(self, section_id: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._patch(f"newsroom/staff/lists/api/sections/{section_id}/", data=data)

    def delete_section(self, section_id: str) -> None:
        self._delete(f"newsroom/staff/lists/api/sections/{section_id}/")

    # -- Public Issues --

    def list_public_issues(self, **params: Any) -> PaginatedIterator:
        return self._list("newsroom/public/api/issues/", params=params)

    def get_public_issue(self, issue_id: str) -> dict[str, Any]:
        return self._get(f"newsroom/public/api/issues/{issue_id}/")

    # -- Public Submissions --

    def list_public_submissions(self, **params: Any) -> PaginatedIterator:
        return self._list("newsroom/public/api/submissions/", params=params)

    def get_public_submission(self, submission_id: str) -> dict[str, Any]:
        return self._get(f"newsroom/public/api/submissions/{submission_id}/")
