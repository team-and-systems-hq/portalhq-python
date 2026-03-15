"""Python SDK for the PortalHQ API."""

from ._version import __version__
from .client import PortalHQClient
from .exceptions import (
    APIError,
    AuthenticationError,
    ForbiddenError,
    NotFoundError,
    PortalHQError,
    RateLimitError,
    ValidationError,
)
from .pagination import PaginatedIterator, PaginatedResponse

__all__ = [
    "__version__",
    "PortalHQClient",
    "PortalHQError",
    "APIError",
    "AuthenticationError",
    "ValidationError",
    "ForbiddenError",
    "NotFoundError",
    "RateLimitError",
    "PaginatedIterator",
    "PaginatedResponse",
]
