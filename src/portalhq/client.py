from __future__ import annotations

import os

from .auth import TokenAuth
from .http import HttpClient
from .resources import (
    AbsencesResource,
    ActivityRollsResource,
    AvailabilitiesResource,
    CampusesResource,
    EventsResource,
    FixturesResource,
    LinksResource,
    MedicalResource,
    MembersResource,
    NewsroomResource,
    ParentalPermissionsResource,
    ReportsResource,
    ResourcesResource,
    SchedulerResource,
    StaffActivitiesResource,
    TodosResource,
)


def _load_dotenv() -> None:
    """Read a ``.env`` file in the current directory into ``os.environ``."""
    env_path = os.path.join(os.getcwd(), ".env")
    if not os.path.isfile(env_path):
        return
    with open(env_path) as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, _, value = line.partition("=")
            key = key.strip()
            value = value.strip().strip("\"'")
            os.environ.setdefault(key, value)


class PortalHQClient:
    """Main client for the PortalHQ API.

    Credentials can be passed explicitly, via environment variables, or via a
    ``.env`` file in the working directory.

    Usage::

        from portalhq import PortalHQClient

        client = PortalHQClient()  # reads from .env / env vars
        # or
        client = PortalHQClient(
            base_url="https://portal.yourschool.edu.au",
            token="...",
        )

        for campus in client.campuses.list():
            print(campus["name"])

    The client can also be used as a context manager to ensure the
    underlying HTTP session is closed::

        with PortalHQClient() as client:
            for campus in client.campuses.list():
                print(campus["name"])
    """

    def __init__(
        self,
        base_url: str | None = None,
        token: str | None = None,
        timeout: int = 30,
    ) -> None:
        _load_dotenv()

        self.base_url = (
            base_url
            or os.environ.get("PORTALHQ_URL")
            or os.environ.get("PORTALHQ_BASE_URL")
            or ""
        )
        if not self.base_url:
            raise ValueError(
                "base_url must be provided or set via PORTALHQ_URL / PORTALHQ_BASE_URL"
            )

        _token = token or os.environ.get("PORTALHQ_TOKEN") or ""
        if not _token:
            raise ValueError(
                "token must be provided or set via PORTALHQ_TOKEN"
            )

        auth = TokenAuth(_token)
        self._http = HttpClient(self.base_url, auth, timeout=timeout)

        self.absences = AbsencesResource(self._http)
        self.activity_rolls = ActivityRollsResource(self._http)
        self.availabilities = AvailabilitiesResource(self._http)
        self.campuses = CampusesResource(self._http)
        self.events = EventsResource(self._http)
        self.fixtures = FixturesResource(self._http)
        self.links = LinksResource(self._http)
        self.medical = MedicalResource(self._http)
        self.members = MembersResource(self._http)
        self.newsroom = NewsroomResource(self._http)
        self.parental_permissions = ParentalPermissionsResource(self._http)
        self.reports = ReportsResource(self._http)
        self.resources = ResourcesResource(self._http)
        self.scheduler = SchedulerResource(self._http)
        self.staff_activities = StaffActivitiesResource(self._http)
        self.todos = TodosResource(self._http)

    def close(self) -> None:
        """Close the underlying HTTP session."""
        self._http.close()

    def __enter__(self) -> PortalHQClient:
        return self

    def __exit__(self, *exc: object) -> None:
        self.close()

    def __repr__(self) -> str:
        return f"PortalHQClient(base_url={self.base_url!r})"
