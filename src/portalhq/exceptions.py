from __future__ import annotations

from typing import Any


class PortalHQError(Exception):
    """Base exception for all PortalHQ SDK errors."""


class APIError(PortalHQError):
    """An error returned by the PortalHQ API."""

    def __init__(
        self,
        status_code: int,
        detail: str = "",
        response: Any = None,
    ) -> None:
        self.status_code = status_code
        self.detail = detail
        self.response = response
        super().__init__(f"[{status_code}] {detail}")


class AuthenticationError(APIError):
    """401 Unauthorized."""


class ValidationError(APIError):
    """400 Bad Request."""


class ForbiddenError(APIError):
    """403 Forbidden."""


class NotFoundError(APIError):
    """404 Not Found."""


class RateLimitError(APIError):
    """429 Too Many Requests."""

    def __init__(
        self,
        status_code: int = 429,
        detail: str = "",
        response: Any = None,
        retry_after: int | None = None,
    ) -> None:
        super().__init__(status_code, detail, response)
        self.retry_after = retry_after
