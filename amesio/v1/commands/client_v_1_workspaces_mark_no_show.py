# Copyright (c) Amesio <support@amesio.com>

"""Mark a booking as no-show."""

from ..command import Command

class ClientV1WorkspacesMarkNoShowCommand(Command):
    """Mark a booking as no-show.

    See: https://amesio.com/business/docs/api/operation/client.v1.workspaces.markNoShow
    """

    def __init__(
        self,
        headers: dict[str, str] | None = None,
        params: dict[str, str] | None = None,
        query: dict[str, object] | None = None,
        body: object | None = None,
    ) -> None:
        """Create a new ClientV1WorkspacesMarkNoShowCommand.

        Args:
            headers: Extra request headers for this call.
            params: Path parameters.
            query: Query string parameters.
            body: Request body.
        """
        super().__init__(
            path="/v1/workspaces/{workspaceId}/bookings/{bookingId}/no-show",
            method="post",
            headers=headers or {},
            params=params,
            query=query,
            body=body,
        )
