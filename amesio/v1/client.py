# Copyright (c) Amesio <support@amesio.com>

"""HTTP client for communicating with the Amesio API."""

from __future__ import annotations

import os
import re
import time
import uuid
from collections.abc import Sequence
from typing import Any, Optional

import httpx

from .command import Command, CommandResult
from .errors import (
    AmesioError,
    UnauthorizedError,
    ForbiddenError,
    NotFoundError,
    ValidationError,
    ConflictError,
    RateLimitError,
    ServerError,
)


# One product a caller names in front of the SDK: name/version, each half an
# RFC 9110 token.
_PRODUCT = re.compile(r"[!#$%&'*+.^_`|~0-9A-Za-z-]+/[!#$%&'*+.^_`|~0-9A-Za-z-]+")
_MAX_PRODUCTS = 8
_MAX_PRODUCT_LENGTH = 64
_TELEMETRY_DISABLED_ENV = "AMESIO_TELEMETRY_DISABLED"
_CREDENTIAL_HEADERS = ("x-api-key", "authorization")


def _valid_products(products: Optional[Sequence[str]]) -> list[str]:
    """The well-formed entries of user_agent_products, in order, at most eight.

    A malformed or overlong entry is dropped rather than raised: a library that
    passes an undefined version must never break its users' requests.
    """
    if not isinstance(products, Sequence) or isinstance(products, (str, bytes)):
        return []

    valid = [
        product
        for product in products
        if isinstance(product, str)
        and len(product) <= _MAX_PRODUCT_LENGTH
        and _PRODUCT.fullmatch(product)
    ]

    return valid[:_MAX_PRODUCTS]


def _user_agent(version: str, products: Optional[Sequence[str]] = None) -> str:
    """The caller's products, then the SDK.

    For example my-crm-sync/2.1.0 amesio-python/1.2.3.
    """
    return " ".join([*_valid_products(products), f"amesio-python/{version}"])


def _telemetry_disabled_by_env() -> bool:
    """Whether AMESIO_TELEMETRY_DISABLED is 1 or true, in any case, spaces ignored."""
    value = os.environ.get(_TELEMETRY_DISABLED_ENV, "")

    return value.strip().lower() in ("1", "true")


def _with_caller_headers(defaults: dict[str, str], headers: Optional[dict[str, str]]) -> dict[str, str]:
    """The defaults overlaid by the caller's headers, compared case-insensitively."""
    caller = headers or {}
    names = {name.lower() for name in caller}
    merged = {name: value for name, value in defaults.items() if name.lower() not in names}

    return {**merged, **caller}


def _split_credentials(headers: dict[str, str]) -> tuple[dict[str, str], dict[str, str]]:
    """The credential headers (X-API-Key, Authorization) and the rest.

    Credentials are compared case-insensitively and the later one wins, as
    httpx itself merges a client's headers.
    """
    credentials: dict[str, str] = {}
    rest: dict[str, str] = {}

    for name, value in headers.items():
        if name.lower() in _CREDENTIAL_HEADERS:
            credentials = _with_caller_headers(credentials, {name: value})
        else:
            rest[name] = value

    return credentials, rest


def _request_credential(api_key: Optional[str], access_token: Optional[str]) -> dict[str, str]:
    """The header for a credential given to send, or none when neither is given."""
    if api_key and access_token:
        raise ValueError("Pass either api_key or access_token to send, not both.")

    if api_key:
        return {"X-API-Key": api_key}

    if access_token:
        return {"Authorization": f"Bearer {access_token}"}

    return {}


class ClientOptions:
    """Configuration options for the API client."""

    def __init__(
        self,
        endpoint: str = "https://api.amesio.com",
        api_key: Optional[str] = None,
        headers: Optional[dict[str, str]] = None,
        timeout: float = 30.0,
        max_retries: int = 3,
        retry_base_delay: float = 0.5,
        access_token: Optional[str] = None,
        user_agent_products: Optional[Sequence[str]] = None,
        telemetry_disabled: bool = False,
    ) -> None:
        """Create client options.

        Args:
            endpoint: Base URL for the API.
            api_key: Workspace API key, sent as the X-API-Key header.
            headers: Default headers to include in every request.
            timeout: Request timeout in seconds.
            max_retries: Maximum number of retries for retryable errors.
            retry_base_delay: Base delay in seconds for exponential backoff.
            access_token: OAuth access token, sent as Authorization: Bearer.
            user_agent_products: Products that name what is built on this SDK,
                each "name/version", sent in this order before
                amesio-python/<version> in X-User-Agent. A malformed entry or
                one over 64 characters is dropped, and only the first eight
                are kept.
            telemetry_disabled: Send no X-User-Agent, and ignore
                user_agent_products. Setting the environment variable
                AMESIO_TELEMETRY_DISABLED to 1 or true does the same. Headers
                passed in headers are still sent.
        """
        self.endpoint = endpoint
        self.api_key = api_key
        self.access_token = access_token
        self.headers = headers or {}
        self.timeout = timeout
        self.max_retries = max_retries
        self.retry_base_delay = retry_base_delay
        self.user_agent_products = user_agent_products
        self.telemetry_disabled = telemetry_disabled


class Client:
    """HTTP client for communicating with the Amesio API."""

    version: str = "1.0.8"

    def __init__(
        self,
        endpoint: str = "https://api.amesio.com",
        api_key: Optional[str] = None,
        headers: Optional[dict[str, str]] = None,
        timeout: float = 30.0,
        max_retries: int = 3,
        retry_base_delay: float = 0.5,
        access_token: Optional[str] = None,
        user_agent_products: Optional[Sequence[str]] = None,
        telemetry_disabled: bool = False,
    ) -> None:
        """Create a new Client.

        Args:
            endpoint: Base URL for the API.
            api_key: Workspace API key, sent as the X-API-Key header.
            headers: Default headers to include in every request.
            timeout: Request timeout in seconds.
            max_retries: Maximum number of retries for retryable errors.
            retry_base_delay: Base delay in seconds for exponential backoff.
            access_token: OAuth access token, sent as Authorization: Bearer.
            user_agent_products: Products that name what is built on this SDK,
                each "name/version", sent in this order before
                amesio-python/<version> in X-User-Agent. A malformed entry or
                one over 64 characters is dropped, and only the first eight
                are kept.
            telemetry_disabled: Send no X-User-Agent, and ignore
                user_agent_products. Setting the environment variable
                AMESIO_TELEMETRY_DISABLED to 1 or true does the same. Headers
                passed in headers are still sent.

        Raises:
            ValueError: When both api_key and access_token are given.
        """
        if api_key and access_token:
            raise ValueError("Pass either api_key or access_token to the Amesio client, not both.")

        self._endpoint = endpoint
        self._max_retries = max_retries
        self._retry_base_delay = retry_base_delay
        self._telemetry_disabled = telemetry_disabled or _telemetry_disabled_by_env()
        self._user_agent: Optional[str] = None
        identification: dict[str, str] = {}

        # The SDK names itself only in X-User-Agent and never sets User-Agent,
        # which stays httpx's own. Caller headers, User-Agent included, win.
        if not self._telemetry_disabled:
            self._user_agent = _user_agent(self.version, user_agent_products)
            identification = {
                "X-User-Agent": self._user_agent,
            }

        self._default_headers: dict[str, str] = _with_caller_headers(identification, headers)

        if api_key:
            self._default_headers["X-API-Key"] = api_key

        if access_token:
            self._default_headers["Authorization"] = f"Bearer {access_token}"

        # The credential rides on each request rather than on the httpx client,
        # so a credential given to send replaces it for that request only.
        self._credential_headers, transport_headers = _split_credentials(self._default_headers)
        self._client = httpx.Client(
            base_url=endpoint,
            headers=transport_headers,
            timeout=timeout,
        )

    def _idempotency_headers(self, command: Command) -> dict[str, str]:
        """One Idempotency-Key per logical call, reused by every retry of it.

        A retried POST or PATCH whose first attempt reached the server would
        otherwise apply twice. A key the caller set on the command is kept.
        """
        if command.method.upper() not in ("POST", "PATCH"):
            return {}

        if any(name.lower() == "idempotency-key" for name in command.headers):
            return {}

        return {"Idempotency-Key": str(uuid.uuid4())}

    def _is_retryable(self, status_code: int) -> bool:
        """Check if a status code is retryable."""
        return status_code == 429 or status_code >= 500

    def _raise_for_status(self, result: CommandResult) -> None:
        """Raise a typed error based on the response status code."""
        status = int(result.status_code)

        if 200 <= status < 300:
            return

        message = ""
        if isinstance(result.body, dict):
            message = result.body.get("message", "")

        if status == 400:
            raise ValidationError(message=message, status_code=status, body=result.body)
        if status == 401:
            raise UnauthorizedError(message=message, status_code=status, body=result.body)
        if status == 403:
            raise ForbiddenError(message=message, status_code=status, body=result.body)
        if status == 404:
            raise NotFoundError(message=message, status_code=status, body=result.body)
        if status == 409:
            raise ConflictError(message=message, status_code=status, body=result.body)
        if status == 429:
            raise RateLimitError(message=message, status_code=status, body=result.body)
        if status >= 500:
            raise ServerError(message=message, status_code=status, body=result.body)

        raise AmesioError(message=message, status_code=status, body=result.body)

    def _credential_for(self, command: Command, credential: dict[str, str]) -> dict[str, str]:
        """The credential for one call: the one given to send, else the client's.

        A header the command sets itself, in any case, wins over both.
        """
        names = {name.lower() for name in command.headers}
        chosen = credential or self._credential_headers

        return {name: value for name, value in chosen.items() if name.lower() not in names}

    def send(
        self,
        command: Command,
        raise_on_error: bool = True,
        *,
        api_key: Optional[str] = None,
        access_token: Optional[str] = None,
    ) -> CommandResult:
        """Send a command to the API with automatic retries.

        Args:
            command: The command instance to execute against the API.
            raise_on_error: If True, raises typed exceptions on non-2xx responses.
            api_key: A workspace API key for this request only, sent as X-API-Key
                in place of every credential the client carries. Every retry of
                the request carries it; the client is unchanged.
            access_token: An OAuth access token for this request only, sent as
                Authorization: Bearer in place of every credential the client
                carries. Pass api_key or access_token, not both. Headers set on
                the command itself still win.

        Returns:
            A CommandResult with success flag, status code, headers, and body.

        Raises:
            ValueError: When both api_key and access_token are given. No request is sent.
            AmesioError: On non-2xx responses (when raise_on_error=True).
        """
        credential = _request_credential(api_key, access_token)
        last_result: Optional[CommandResult] = None
        extra_headers = {
            **self._credential_for(command, credential),
            **self._idempotency_headers(command),
        }

        for attempt in range(self._max_retries + 1):
            result = command.send(self._client, extra_headers)
            last_result = result

            if result.success:
                return result

            status = int(result.status_code)

            if not self._is_retryable(status) or attempt == self._max_retries:
                break

            delay = self._retry_base_delay * (2 ** attempt)
            time.sleep(delay)

        if raise_on_error and last_result and not last_result.success:
            self._raise_for_status(last_result)

        return last_result  # type: ignore[return-value]

    def close(self) -> None:
        """Close the underlying HTTP client."""
        self._client.close()

    def __enter__(self) -> "Client":
        return self

    def __exit__(self, *args: object) -> None:
        self.close()
