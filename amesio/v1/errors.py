# Copyright (c) Amesio <support@amesio.com>

"""Typed error classes for the Amesio API."""

from __future__ import annotations

from typing import Any, Optional


class AmesioError(Exception):
    """Base error for all Amesio API errors."""

    def __init__(
        self,
        message: str = "",
        status_code: int = 0,
        body: Optional[Any] = None,
    ) -> None:
        """Create a new AmesioError.

        Args:
            message: Human-readable error message.
            status_code: HTTP status code.
            body: Raw response body.
        """
        super().__init__(message)
        self.message = message
        self.status_code = status_code
        self.body = body


class ValidationError(AmesioError):
    """Raised when the request input is invalid (400)."""


class UnauthorizedError(AmesioError):
    """Raised when authentication fails (401)."""


class ForbiddenError(AmesioError):
    """Raised when the user lacks permission (403)."""


class NotFoundError(AmesioError):
    """Raised when the resource is not found (404)."""


class ConflictError(AmesioError):
    """Raised when a resource conflict occurs (409)."""


class RateLimitError(AmesioError):
    """Raised when the rate limit is exceeded (429)."""


class ServerError(AmesioError):
    """Raised when the server encounters an error (5xx)."""
