from __future__ import annotations

import logging
from typing import Any

import requests

from .auth import TokenAuth
from .exceptions import (
    APIError,
    AuthenticationError,
    ForbiddenError,
    NotFoundError,
    RateLimitError,
    ValidationError,
)

logger = logging.getLogger("portalhq")


class HttpClient:
    """Thin wrapper around :class:`requests.Session` with auth and error handling."""

    def __init__(
        self,
        base_url: str,
        auth: TokenAuth,
        timeout: int = 30,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.auth = auth
        self.timeout = timeout
        self.session = requests.Session()

    def close(self) -> None:
        """Close the underlying session and release connection pool resources."""
        self.session.close()

    def _url(self, path: str) -> str:
        return f"{self.base_url}/{path.lstrip('/')}"

    def _headers(self) -> dict[str, str]:
        return {
            **self.auth.get_headers(),
            "Accept": "application/json",
        }

    @staticmethod
    def _clean_params(params: dict[str, Any] | None) -> dict[str, Any] | None:
        if params is None:
            return None
        return {k: v for k, v in params.items() if v is not None}

    def _raise_for_status(self, response: requests.Response) -> None:
        if response.ok:
            return

        try:
            body = response.json()
            detail = body.get("detail", "") or str(body)
        except (ValueError, KeyError):
            detail = response.text

        status = response.status_code
        kwargs = dict(status_code=status, detail=detail, response=response)

        if status == 400:
            raise ValidationError(**kwargs)
        if status == 401:
            raise AuthenticationError(**kwargs)
        if status == 403:
            raise ForbiddenError(**kwargs)
        if status == 404:
            raise NotFoundError(**kwargs)
        if status == 429:
            retry_after = response.headers.get("Retry-After")
            raise RateLimitError(
                **kwargs,
                retry_after=int(retry_after) if retry_after else None,
            )
        raise APIError(**kwargs)

    def get(
        self,
        path: str,
        params: dict[str, Any] | None = None,
    ) -> requests.Response:
        url = self._url(path)
        logger.debug("GET %s params=%s", url, params)
        response = self.session.get(
            url,
            headers=self._headers(),
            params=self._clean_params(params),
            timeout=self.timeout,
        )
        self._raise_for_status(response)
        return response

    def post(
        self,
        path: str,
        json: Any | None = None,
        params: dict[str, Any] | None = None,
    ) -> requests.Response:
        url = self._url(path)
        logger.debug("POST %s", url)
        response = self.session.post(
            url,
            headers=self._headers(),
            json=json,
            params=self._clean_params(params),
            timeout=self.timeout,
        )
        self._raise_for_status(response)
        return response

    def put(
        self,
        path: str,
        json: Any | None = None,
        params: dict[str, Any] | None = None,
    ) -> requests.Response:
        url = self._url(path)
        logger.debug("PUT %s", url)
        response = self.session.put(
            url,
            headers=self._headers(),
            json=json,
            params=self._clean_params(params),
            timeout=self.timeout,
        )
        self._raise_for_status(response)
        return response

    def patch(
        self,
        path: str,
        json: Any | None = None,
        params: dict[str, Any] | None = None,
    ) -> requests.Response:
        url = self._url(path)
        logger.debug("PATCH %s", url)
        response = self.session.patch(
            url,
            headers=self._headers(),
            json=json,
            params=self._clean_params(params),
            timeout=self.timeout,
        )
        self._raise_for_status(response)
        return response

    def delete(
        self,
        path: str,
        params: dict[str, Any] | None = None,
    ) -> requests.Response:
        url = self._url(path)
        logger.debug("DELETE %s", url)
        response = self.session.delete(
            url,
            headers=self._headers(),
            params=self._clean_params(params),
            timeout=self.timeout,
        )
        self._raise_for_status(response)
        return response
