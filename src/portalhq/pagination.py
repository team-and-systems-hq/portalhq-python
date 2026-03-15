from __future__ import annotations

import logging
from typing import Any, Iterator

from .http import HttpClient

logger = logging.getLogger("portalhq")

_MAX_PAGES = 10_000  # safety limit to prevent infinite loops


class PaginatedResponse:
    """Wraps a single page of DRF paginated results."""

    def __init__(self, data: dict[str, Any]) -> None:
        self.count: int = data.get("count", 0)
        self.next: str | None = data.get("next")
        self.previous: str | None = data.get("previous")
        self.results: list[dict[str, Any]] = data.get("results", [])


class PaginatedIterator:
    """Lazily iterates through all pages of a DRF paginated endpoint.

    The iterator resets when ``__iter__`` is called, so it can be
    re-iterated.  A safety limit of :data:`_MAX_PAGES` prevents infinite
    loops if the API returns a ``next`` link that never terminates.

    Usage::

        for item in PaginatedIterator(http, "/api/v1/campuses/"):
            print(item)
    """

    def __init__(
        self,
        http: HttpClient,
        path: str,
        params: dict[str, Any] | None = None,
        page_size: int = 100,
    ) -> None:
        self._http = http
        self._path = path
        self._params = dict(params or {})
        self._params["page_size"] = page_size
        self._page: int = 1
        self._items: list[dict[str, Any]] = []
        self._index: int = 0
        self._exhausted: bool = False
        self._total: int | None = None

    def __iter__(self) -> Iterator[dict[str, Any]]:
        self._page = 1
        self._items = []
        self._index = 0
        self._exhausted = False
        self._total = None
        return self

    def __next__(self) -> dict[str, Any]:
        while self._index >= len(self._items):
            if self._exhausted:
                raise StopIteration
            self._fetch_page()

        item = self._items[self._index]
        self._index += 1
        return item

    def _fetch_page(self) -> None:
        if self._page > _MAX_PAGES:
            logger.warning("Pagination safety limit reached (%d pages)", _MAX_PAGES)
            self._exhausted = True
            return

        params = {**self._params, "page": self._page}
        response = self._http.get(self._path, params=params)
        data = response.json()

        # Some endpoints return a plain list instead of paginated envelope
        if isinstance(data, list):
            self._items = data
            self._exhausted = True
            return

        page = PaginatedResponse(data)
        self._total = page.count
        self._items.extend(page.results)
        self._page += 1

        if not page.next or not page.results:
            self._exhausted = True
