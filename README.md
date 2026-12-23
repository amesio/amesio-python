# Amesio

[![PyPI](https://img.shields.io/pypi/v/amesio)](https://pypi.org/project/amesio/)

Official Amesio Python SDK.

📖 **[Documentation](https://amesio.com/business/docs/sdks/python)** · 📦 **[PyPI](https://pypi.org/project/amesio/)** · 🐙 **[Source](https://github.com/amesio/amesio-python)**

## Install

On **PyPI**: [`amesio`](https://pypi.org/project/amesio/)

```bash
pip install amesio
```

## Supported runtimes

Python 3.11 or later (`python_requires`).

## Quick start

```python
import os

from amesio import Client, ClientV1UsersWhoamiCommand

with Client(api_key=os.environ["AMESIO_API_KEY"]) as client:
    result = client.send(ClientV1UsersWhoamiCommand())

    print(result.body)
```

`amesio` gives the latest API version, the same as `amesio.v1` today. Import `amesio.v1` to stay on that version when
a later one ships.

The client talks to `https://api.amesio.com` unless you pass `endpoint`.

## Authentication

| Option | Sent as | For |
|---|---|---|
| `api_key` | `X-API-Key: <key>` | Server-side code acting for your own workspace. Never ship a key to a browser or an app. |
| `access_token` | `Authorization: Bearer <token>` | An app's OAuth access token, for workspaces and people who installed it. |

An API key cannot book, move or cancel a booking, charge, or add a client: those take an app's access token.

To use another credential for one request, give it to `send`:

```python
result = client.send(ClientV1UsersWhoamiCommand(), access_token="<user-access-token>")
```

A credential given to `send` (`api_key` or `access_token`, not both) replaces the client's for that request only.

## Errors

`send` raises a typed error on a non-2xx answer (pass `raise_on_error=False` to get the result instead):
`ValidationError` (400), `UnauthorizedError` (401), `ForbiddenError` (403), `NotFoundError` (404), `ConflictError`
(409), `RateLimitError` (429) and `ServerError` (5xx), all subclasses of `amesio.AmesioError`.

```python
from amesio import ClientV1WorkspacesReadWorkspaceBookingCommand, NotFoundError

try:
    client.send(ClientV1WorkspacesReadWorkspaceBookingCommand(
        params={"workspaceId": "<workspace-id>", "bookingId": "<booking-id>"},
    ))
except NotFoundError as error:
    print(f"not found ({error.status_code})")
```

## Pagination

A list answers `{"items": [...], "nextCursor": "..."}`. Send the same command again with `cursor` set to `nextCursor`
until it is absent:

```python
from amesio import ClientV1WorkspacesReadWorkspaceBookingsCommand

cursor = None

while True:
    query = {"limit": 100}

    if cursor:
        query["cursor"] = cursor

    page = client.send(ClientV1WorkspacesReadWorkspaceBookingsCommand(
        params={"workspaceId": "<workspace-id>"},
        query=query,
    )).body

    for booking in page["items"]:
        print(booking["id"])

    cursor = page.get("nextCursor")

    if not cursor:
        break
```

For every operation, see the [documentation](https://amesio.com/business/docs/sdks/python).

## Telemetry

Every request this SDK sends carries an `X-User-Agent` header naming the SDK and its version, for example
`amesio-python/1.0.0`. Nothing else about
the machine it runs on is collected: never host names, internal IP addresses, directory paths, environment variables,
installed package lists, the language or runtime version, the operating system or the user.

Amesio uses this header only for maintaining API compatibility, debugging, and planning SDK deprecations. It keeps
only aggregate counts per software name and version, never stored with your account, API key or IP address. See the
[Privacy Policy](https://amesio.com/legal/privacy).

To turn it off, pass `telemetry_disabled=True` when you create the client, or set the environment variable
`AMESIO_TELEMETRY_DISABLED=1`.

For example:

```python
client = Client(
    api_key=os.environ["AMESIO_API_KEY"],
    telemetry_disabled=True,
)
```

## License

[Apache 2.0](https://github.com/amesio/amesio-python/blob/main/LICENSE)
