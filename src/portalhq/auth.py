from __future__ import annotations


class TokenAuth:
    """DRF Token authentication.

    PortalHQ uses Django REST Framework's ``TokenAuthentication``.
    Every request includes an ``Authorization: Token <value>`` header.
    """

    def __init__(self, token: str) -> None:
        if not token:
            raise ValueError("token must not be empty")
        self.token = token

    def get_headers(self) -> dict[str, str]:
        return {"Authorization": f"Token {self.token}"}
