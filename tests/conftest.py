from __future__ import annotations

import os

import pytest

from portalhq import PortalHQClient


@pytest.fixture()
def _clean_env(monkeypatch: pytest.MonkeyPatch):
    """Remove PortalHQ env vars so unit tests don't pick up real creds."""
    for key in ("PORTALHQ_URL", "PORTALHQ_BASE_URL", "PORTALHQ_TOKEN"):
        monkeypatch.delenv(key, raising=False)


@pytest.fixture(scope="session")
def client() -> PortalHQClient:
    """Session-scoped client for integration tests.

    Reads credentials from .env file or environment variables.
    """
    from portalhq.client import _load_dotenv

    _load_dotenv()
    url = os.environ.get("PORTALHQ_URL", "")
    token = os.environ.get("PORTALHQ_TOKEN", "")
    if not url or not token:
        pytest.skip("PORTALHQ_URL and PORTALHQ_TOKEN required for integration tests")
    return PortalHQClient(base_url=url, token=token)
