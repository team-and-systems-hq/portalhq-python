"""Integration tests — require a live PortalHQ instance.

Run with:  pytest tests/test_integration.py -v

Requires PORTALHQ_URL and PORTALHQ_TOKEN environment variables (or .env file).
"""

from __future__ import annotations

import pytest

from portalhq import NotFoundError, PaginatedIterator, PortalHQClient


class TestCampuses:
    def test_list(self, client: PortalHQClient):
        result = client.campuses.list()
        assert isinstance(result, PaginatedIterator)
        items = list(result)
        assert isinstance(items, list)

    def test_list_page(self, client: PortalHQClient):
        result = client.campuses._list_page("api/v1/campuses/")
        assert isinstance(result, (dict, list))


class TestMembers:
    def test_list(self, client: PortalHQClient):
        result = client.members.list()
        assert isinstance(result, PaginatedIterator)
        first_page = []
        for i, member in enumerate(result):
            first_page.append(member)
            if i >= 2:
                break
        if first_page:
            assert "id" in first_page[0] or "uuid" in first_page[0]

    def test_list_v2(self, client: PortalHQClient):
        result = client.members.list_v2()
        assert isinstance(result, PaginatedIterator)

    def test_list_students(self, client: PortalHQClient):
        result = client.members.list_students()
        assert isinstance(result, PaginatedIterator)


class TestEvents:
    def test_list(self, client: PortalHQClient):
        result = client.events.list()
        assert isinstance(result, PaginatedIterator)

    def test_list_categories(self, client: PortalHQClient):
        result = client.events.list_categories()
        assert isinstance(result, PaginatedIterator)

    def test_list_locations(self, client: PortalHQClient):
        result = client.events.list_locations()
        assert isinstance(result, PaginatedIterator)


class TestNewsroom:
    def test_list_campaigns(self, client: PortalHQClient):
        result = client.newsroom.list_campaigns()
        assert isinstance(result, PaginatedIterator)

    def test_list_lists(self, client: PortalHQClient):
        result = client.newsroom.list_lists()
        assert isinstance(result, PaginatedIterator)

    def test_list_contacts(self, client: PortalHQClient):
        result = client.newsroom.list_contacts()
        assert isinstance(result, PaginatedIterator)


class TestFixtures:
    def test_list_activities(self, client: PortalHQClient):
        result = client.fixtures.list_activities()
        assert isinstance(result, PaginatedIterator)

    def test_list_teams(self, client: PortalHQClient):
        result = client.fixtures.list_teams()
        assert isinstance(result, PaginatedIterator)

    def test_list_venues(self, client: PortalHQClient):
        result = client.fixtures.list_venues()
        assert isinstance(result, PaginatedIterator)


class TestAbsences:
    def test_list_categories(self, client: PortalHQClient):
        result = client.absences.list_categories()
        assert isinstance(result, PaginatedIterator)

    def test_list(self, client: PortalHQClient):
        result = client.absences.list()
        assert isinstance(result, PaginatedIterator)


class TestReports:
    def test_list_periods(self, client: PortalHQClient):
        result = client.reports.list_periods()
        assert isinstance(result, PaginatedIterator)


class TestScheduler:
    def test_list(self, client: PortalHQClient):
        result = client.scheduler.list()
        assert isinstance(result, PaginatedIterator)


class TestTodos:
    def test_list(self, client: PortalHQClient):
        result = client.todos.list()
        assert isinstance(result, PaginatedIterator)


class TestNotFound:
    def test_get_nonexistent_raises(self, client: PortalHQClient):
        with pytest.raises(NotFoundError):
            client.campuses.get("00000000-0000-0000-0000-000000000000")
