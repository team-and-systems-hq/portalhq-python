from __future__ import annotations

from typing import Any

from ..http import HttpClient
from ..pagination import PaginatedIterator


class BaseResource:
    """Base class for all API resource modules."""

    def __init__(self, http: HttpClient) -> None:
        self._http = http

    def _url(self, *parts: str) -> str:
        return "/".join(str(p).strip("/") for p in parts if p) + "/"

    def _list(
        self,
        path: str,
        params: dict[str, Any] | None = None,
        page_size: int = 100,
    ) -> PaginatedIterator:
        return PaginatedIterator(self._http, path, params=params, page_size=page_size)

    def _list_page(
        self,
        path: str,
        params: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        return self._http.get(path, params=params).json()

    def _get(self, path: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        return self._http.get(path, params=params).json()

    def _post(
        self,
        path: str,
        data: Any | None = None,
        params: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        return self._http.post(path, json=data, params=params).json()

    def _put(
        self,
        path: str,
        data: Any | None = None,
        params: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        return self._http.put(path, json=data, params=params).json()

    def _patch(
        self,
        path: str,
        data: Any | None = None,
        params: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        return self._http.patch(path, json=data, params=params).json()

    def _delete(self, path: str, params: dict[str, Any] | None = None) -> None:
        self._http.delete(path, params=params)
