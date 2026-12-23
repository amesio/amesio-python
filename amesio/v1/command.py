# Copyright (c) Amesio <support@amesio.com>

"""Base command class for API requests."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Any, Optional
from urllib.parse import quote

import httpx


@dataclass
class CommandResult:
    """Result of an API command execution."""

    success: bool
    status_code: str
    headers: dict[str, str]
    body: Any


@dataclass
class MultipartField:
    """Configuration for a single field in a multipart form upload."""

    name: str
    is_file: bool


@dataclass
class Command:
    """Encapsulates an API request with typed input and HTTP transport logic."""

    path: str
    method: str
    headers: dict[str, str] = field(default_factory=dict)
    params: Optional[dict[str, str]] = None
    query: Optional[dict[str, Any]] = None
    body: Optional[Any] = None
    content_type: Optional[str] = None
    multipart_fields: Optional[list[MultipartField]] = None

    _PATH_PARAM_RE = re.compile(r"\{([a-zA-Z0-9]+)\}")

    def _compile_path(self) -> str:
        """Replace path parameter placeholders with actual values."""
        if not self.params:
            return self.path

        def replacer(match: re.Match[str]) -> str:
            key = match.group(1)

            if key not in self.params:  # type: ignore[operator]
                return match.group(0)

            # One path segment: "/", "?" and "#" in a value must not reshape the URL.
            return quote(str(self.params[key]), safe="")  # type: ignore[index]

        return self._PATH_PARAM_RE.sub(replacer, self.path)

    def _build_multipart(self) -> tuple[dict[str, Any], dict[str, tuple[Any, ...]]]:
        """Split body into form fields and file uploads for httpx multipart encoding."""
        assert self.body is not None
        assert self.multipart_fields is not None

        data: dict[str, Any] = {}
        files: dict[str, tuple[Any, ...]] = {}
        field_map = {f.name: f for f in self.multipart_fields}

        for key, value in self.body.items():
            if value is None:
                continue

            config = field_map.get(key)
            if config and config.is_file and isinstance(value, dict) and "buffer" in value:
                filename = value.get("filename") or key
                mime_type = value.get("mimeType") or "application/octet-stream"
                files[key] = (filename, value["buffer"], mime_type)
            else:
                data[key] = value

        return data, files

    def send(
        self,
        client: httpx.Client,
        extra_headers: Optional[dict[str, str]] = None,
    ) -> CommandResult:
        """Execute the command against the API client.

        Args:
            client: The httpx Client to use for sending the request.
            extra_headers: Headers added under the command's own (which win).

        Returns:
            A CommandResult with success flag, status code, headers, and body.
        """
        url = self._compile_path()
        is_multipart = (
            self.content_type == "multipart/form-data"
            and self.multipart_fields is not None
            and self.body is not None
        )

        request_kwargs: dict[str, Any] = {
            "method": self.method,
            "url": url,
            "headers": {**(extra_headers or {}), **self.headers},
            "params": self.query,
        }

        if is_multipart:
            data, files = self._build_multipart()
            request_kwargs["data"] = data
            request_kwargs["files"] = files
        elif self.body is not None:
            request_kwargs["json"] = self.body

        try:
            response = client.request(**request_kwargs)

            success = 200 <= response.status_code < 300

            return CommandResult(
                success=success,
                status_code=str(response.status_code),
                headers=dict(response.headers),
                body=response.json() if response.content else None,
            )
        except httpx.HTTPError as exc:
            raise exc
