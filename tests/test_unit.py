"""Unit tests — no network calls."""

from __future__ import annotations

import json
from unittest.mock import patch

import pytest
import responses

import portalhq
from portalhq import PortalHQClient, __version__
from portalhq.auth import TokenAuth
from portalhq.exceptions import (
    APIError,
    AuthenticationError,
    ForbiddenError,
    NotFoundError,
    PortalHQError,
    RateLimitError,
    ValidationError,
)
from portalhq.http import HttpClient
from portalhq.pagination import PaginatedIterator, PaginatedResponse

BASE = "https://example.com"


# -- Version --


def test_version_is_string():
    assert isinstance(__version__, str)
    assert __version__


# -- Auth --


def test_token_auth_headers():
    auth = TokenAuth("abc123")
    headers = auth.get_headers()
    assert headers == {"Authorization": "Token abc123"}


def test_token_auth_rejects_empty():
    with pytest.raises(ValueError):
        TokenAuth("")


# -- Exception hierarchy --


def test_exception_hierarchy():
    assert issubclass(APIError, PortalHQError)
    assert issubclass(AuthenticationError, APIError)
    assert issubclass(ValidationError, APIError)
    assert issubclass(ForbiddenError, APIError)
    assert issubclass(NotFoundError, APIError)
    assert issubclass(RateLimitError, APIError)


def test_api_error_attributes():
    err = APIError(status_code=500, detail="boom")
    assert err.status_code == 500
    assert err.detail == "boom"
    assert "500" in str(err)
    assert "boom" in str(err)


def test_rate_limit_error_retry_after():
    err = RateLimitError(retry_after=60)
    assert err.retry_after == 60
    assert err.status_code == 429


# -- HttpClient --


def test_http_client_url_construction():
    auth = TokenAuth("tok")
    http = HttpClient(f"{BASE}/", auth)
    assert http._url("/api/v1/foo/") == f"{BASE}/api/v1/foo/"
    assert http._url("api/v1/foo/") == f"{BASE}/api/v1/foo/"


def test_http_client_strips_trailing_slash():
    auth = TokenAuth("tok")
    http = HttpClient(f"{BASE}///", auth)
    assert http.base_url == BASE


def test_clean_params_removes_none():
    assert HttpClient._clean_params({"a": 1, "b": None}) == {"a": 1}
    assert HttpClient._clean_params(None) is None


def test_http_client_close():
    auth = TokenAuth("tok")
    http = HttpClient(BASE, auth)
    http.close()  # should not raise


# -- HttpClient error mapping --


@responses.activate
def test_raise_400_validation_error():
    responses.add(responses.GET, f"{BASE}/api/test/", json={"detail": "Invalid data"}, status=400)
    http = HttpClient(BASE, TokenAuth("tok"))
    with pytest.raises(ValidationError) as exc_info:
        http.get("api/test/")
    assert exc_info.value.status_code == 400
    assert "Invalid data" in exc_info.value.detail


@responses.activate
def test_raise_401_authentication_error():
    responses.add(responses.GET, f"{BASE}/api/test/", json={"detail": "Invalid token."}, status=401)
    http = HttpClient(BASE, TokenAuth("tok"))
    with pytest.raises(AuthenticationError) as exc_info:
        http.get("api/test/")
    assert exc_info.value.status_code == 401


@responses.activate
def test_raise_403_forbidden_error():
    responses.add(responses.GET, f"{BASE}/api/test/", json={"detail": "Forbidden"}, status=403)
    http = HttpClient(BASE, TokenAuth("tok"))
    with pytest.raises(ForbiddenError) as exc_info:
        http.get("api/test/")
    assert exc_info.value.status_code == 403


@responses.activate
def test_raise_404_not_found_error():
    responses.add(responses.GET, f"{BASE}/api/test/", json={"detail": "Not found."}, status=404)
    http = HttpClient(BASE, TokenAuth("tok"))
    with pytest.raises(NotFoundError) as exc_info:
        http.get("api/test/")
    assert exc_info.value.status_code == 404
    assert "Not found" in exc_info.value.detail


@responses.activate
def test_raise_429_rate_limit_error():
    responses.add(
        responses.GET,
        f"{BASE}/api/test/",
        json={"detail": "Throttled"},
        status=429,
        headers={"Retry-After": "30"},
    )
    http = HttpClient(BASE, TokenAuth("tok"))
    with pytest.raises(RateLimitError) as exc_info:
        http.get("api/test/")
    assert exc_info.value.status_code == 429
    assert exc_info.value.retry_after == 30


@responses.activate
def test_raise_429_without_retry_after():
    responses.add(responses.GET, f"{BASE}/api/test/", json={"detail": "Throttled"}, status=429)
    http = HttpClient(BASE, TokenAuth("tok"))
    with pytest.raises(RateLimitError) as exc_info:
        http.get("api/test/")
    assert exc_info.value.retry_after is None


@responses.activate
def test_raise_500_generic_api_error():
    responses.add(responses.GET, f"{BASE}/api/test/", json={"detail": "Server error"}, status=500)
    http = HttpClient(BASE, TokenAuth("tok"))
    with pytest.raises(APIError) as exc_info:
        http.get("api/test/")
    assert exc_info.value.status_code == 500
    assert not isinstance(exc_info.value, (ValidationError, AuthenticationError, ForbiddenError, NotFoundError, RateLimitError))


@responses.activate
def test_raise_for_non_json_error_response():
    responses.add(responses.GET, f"{BASE}/api/test/", body="<html>Bad Gateway</html>", status=502)
    http = HttpClient(BASE, TokenAuth("tok"))
    with pytest.raises(APIError) as exc_info:
        http.get("api/test/")
    assert exc_info.value.status_code == 502
    assert "Bad Gateway" in exc_info.value.detail


@responses.activate
def test_error_detail_fallback_to_str_body():
    responses.add(responses.GET, f"{BASE}/api/test/", json={"error": "oops"}, status=400)
    http = HttpClient(BASE, TokenAuth("tok"))
    with pytest.raises(ValidationError) as exc_info:
        http.get("api/test/")
    # detail should be str(body) when "detail" key is missing
    assert "oops" in exc_info.value.detail


# -- HttpClient HTTP methods --


@responses.activate
def test_post():
    responses.add(responses.POST, f"{BASE}/api/test/", json={"id": "123"}, status=201)
    http = HttpClient(BASE, TokenAuth("tok"))
    resp = http.post("api/test/", json={"name": "foo"})
    assert resp.json() == {"id": "123"}
    assert json.loads(responses.calls[0].request.body) == {"name": "foo"}


@responses.activate
def test_put():
    responses.add(responses.PUT, f"{BASE}/api/test/1/", json={"id": "1"}, status=200)
    http = HttpClient(BASE, TokenAuth("tok"))
    resp = http.put("api/test/1/", json={"name": "bar"})
    assert resp.json() == {"id": "1"}


@responses.activate
def test_patch():
    responses.add(responses.PATCH, f"{BASE}/api/test/1/", json={"id": "1"}, status=200)
    http = HttpClient(BASE, TokenAuth("tok"))
    resp = http.patch("api/test/1/", json={"name": "baz"})
    assert resp.json() == {"id": "1"}


@responses.activate
def test_delete():
    responses.add(responses.DELETE, f"{BASE}/api/test/1/", status=204)
    http = HttpClient(BASE, TokenAuth("tok"))
    resp = http.delete("api/test/1/")
    assert resp.status_code == 204


# -- Pagination --


def test_paginated_response():
    data = {"count": 5, "next": "http://x/?page=2", "previous": None, "results": [{"id": 1}]}
    page = PaginatedResponse(data)
    assert page.count == 5
    assert page.next == "http://x/?page=2"
    assert page.previous is None
    assert len(page.results) == 1


def test_paginated_response_empty():
    page = PaginatedResponse({"count": 0, "next": None, "previous": None, "results": []})
    assert page.count == 0
    assert page.results == []
    assert page.next is None


@responses.activate
def test_paginated_iterator_single_page():
    responses.add(
        responses.GET,
        f"{BASE}/api/items/",
        json={"count": 2, "next": None, "previous": None, "results": [{"id": 1}, {"id": 2}]},
    )
    http = HttpClient(BASE, TokenAuth("tok"))
    items = list(PaginatedIterator(http, "api/items/"))
    assert len(items) == 2
    assert items[0]["id"] == 1
    assert items[1]["id"] == 2


@responses.activate
def test_paginated_iterator_multiple_pages():
    responses.add(
        responses.GET,
        f"{BASE}/api/items/",
        json={"count": 3, "next": "http://x/?page=2", "previous": None, "results": [{"id": 1}]},
    )
    responses.add(
        responses.GET,
        f"{BASE}/api/items/",
        json={"count": 3, "next": "http://x/?page=3", "previous": "http://x/?page=1", "results": [{"id": 2}]},
    )
    responses.add(
        responses.GET,
        f"{BASE}/api/items/",
        json={"count": 3, "next": None, "previous": "http://x/?page=2", "results": [{"id": 3}]},
    )
    http = HttpClient(BASE, TokenAuth("tok"))
    items = list(PaginatedIterator(http, "api/items/", page_size=1))
    assert len(items) == 3
    assert [i["id"] for i in items] == [1, 2, 3]


@responses.activate
def test_paginated_iterator_empty_results():
    responses.add(
        responses.GET,
        f"{BASE}/api/items/",
        json={"count": 0, "next": None, "previous": None, "results": []},
    )
    http = HttpClient(BASE, TokenAuth("tok"))
    items = list(PaginatedIterator(http, "api/items/"))
    assert items == []


@responses.activate
def test_paginated_iterator_list_response():
    """Some endpoints return a plain list instead of a paginated envelope."""
    responses.add(
        responses.GET,
        f"{BASE}/api/items/",
        json=[{"id": 1}, {"id": 2}],
    )
    http = HttpClient(BASE, TokenAuth("tok"))
    items = list(PaginatedIterator(http, "api/items/"))
    assert len(items) == 2


@responses.activate
def test_paginated_iterator_re_iteration():
    """Iterator can be iterated more than once (resets on __iter__)."""
    responses.add(
        responses.GET,
        f"{BASE}/api/items/",
        json={"count": 1, "next": None, "previous": None, "results": [{"id": 1}]},
    )
    responses.add(
        responses.GET,
        f"{BASE}/api/items/",
        json={"count": 1, "next": None, "previous": None, "results": [{"id": 1}]},
    )
    http = HttpClient(BASE, TokenAuth("tok"))
    it = PaginatedIterator(http, "api/items/")
    first = list(it)
    second = list(it)
    assert first == second == [{"id": 1}]


@responses.activate
def test_paginated_iterator_stops_on_empty_results_with_next():
    """Safety: stop if results are empty even if next is set (broken API)."""
    responses.add(
        responses.GET,
        f"{BASE}/api/items/",
        json={"count": 100, "next": "http://x/?page=2", "previous": None, "results": []},
    )
    http = HttpClient(BASE, TokenAuth("tok"))
    items = list(PaginatedIterator(http, "api/items/"))
    assert items == []


# -- Client construction --


@pytest.mark.usefixtures("_clean_env")
@patch("portalhq.client._load_dotenv")
def test_client_requires_url(_mock):
    with pytest.raises(ValueError, match="base_url"):
        PortalHQClient(token="tok")


@pytest.mark.usefixtures("_clean_env")
@patch("portalhq.client._load_dotenv")
def test_client_requires_token(_mock):
    with pytest.raises(ValueError, match="token"):
        PortalHQClient(base_url=BASE)


@pytest.mark.usefixtures("_clean_env")
def test_client_explicit_params():
    c = PortalHQClient(base_url=BASE, token="tok")
    assert c.base_url == BASE
    assert repr(c) == f"PortalHQClient(base_url={BASE!r})"


@pytest.mark.usefixtures("_clean_env")
def test_client_has_all_resources():
    c = PortalHQClient(base_url=BASE, token="t")
    resource_names = [
        "absences",
        "activity_rolls",
        "availabilities",
        "campuses",
        "events",
        "fixtures",
        "links",
        "medical",
        "members",
        "newsroom",
        "parental_permissions",
        "reports",
        "resources",
        "scheduler",
        "staff_activities",
        "todos",
    ]
    for name in resource_names:
        assert hasattr(c, name), f"Client missing resource: {name}"


@pytest.mark.usefixtures("_clean_env")
def test_client_context_manager():
    with PortalHQClient(base_url=BASE, token="tok") as c:
        assert c.base_url == BASE
    # session should be closed but client object still usable for repr
    assert repr(c) == f"PortalHQClient(base_url={BASE!r})"


@pytest.mark.usefixtures("_clean_env")
def test_client_close():
    c = PortalHQClient(base_url=BASE, token="tok")
    c.close()  # should not raise


# -- Resource integration (mocked HTTP) --


@responses.activate
@pytest.mark.usefixtures("_clean_env")
def test_resource_list_returns_paginated_iterator():
    responses.add(
        responses.GET,
        f"{BASE}/api/v1/campuses/",
        json={"count": 1, "next": None, "previous": None, "results": [{"id": "abc", "name": "Main"}]},
    )
    c = PortalHQClient(base_url=BASE, token="tok")
    items = list(c.campuses.list())
    assert len(items) == 1
    assert items[0]["name"] == "Main"


@responses.activate
@pytest.mark.usefixtures("_clean_env")
def test_resource_get_returns_dict():
    responses.add(
        responses.GET,
        f"{BASE}/api/v1/campuses/abc/",
        json={"id": "abc", "name": "Main"},
    )
    c = PortalHQClient(base_url=BASE, token="tok")
    campus = c.campuses.get("abc")
    assert campus["id"] == "abc"


@responses.activate
@pytest.mark.usefixtures("_clean_env")
def test_resource_create():
    responses.add(
        responses.POST,
        f"{BASE}/api/v1/campuses/",
        json={"id": "new", "name": "New Campus"},
        status=201,
    )
    c = PortalHQClient(base_url=BASE, token="tok")
    campus = c.campuses.create({"name": "New Campus"})
    assert campus["id"] == "new"


@responses.activate
@pytest.mark.usefixtures("_clean_env")
def test_resource_delete():
    responses.add(responses.DELETE, f"{BASE}/api/v1/campuses/abc/", status=204)
    c = PortalHQClient(base_url=BASE, token="tok")
    c.campuses.delete("abc")  # should not raise


# -- Public API exports --


def test_public_exports():
    expected = {
        "PortalHQClient",
        "__version__",
        "PortalHQError",
        "APIError",
        "AuthenticationError",
        "ValidationError",
        "ForbiddenError",
        "NotFoundError",
        "RateLimitError",
        "PaginatedIterator",
        "PaginatedResponse",
    }
    assert expected.issubset(set(portalhq.__all__))
