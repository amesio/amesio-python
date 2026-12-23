# Copyright (c) Amesio <support@amesio.com>

"""Read one booking of a workspace by ID."""

from ..command import Command

class ClientV1WorkspacesReadWorkspaceBookingCommand(Command):
    """Read one booking of a workspace by ID.

    See: https://amesio.com/business/docs/api/operation/client.v1.workspaces.readWorkspaceBooking
    """

    def __init__(
        self,
        headers: dict[str, str] | None = None,
        params: dict[str, str] | None = None,
        query: dict[str, object] | None = None,
    ) -> None:
        """Create a new ClientV1WorkspacesReadWorkspaceBookingCommand.

        Args:
            headers: Extra request headers for this call.
            params: Path parameters.
            query: Query string parameters.
        """
        super().__init__(
            path="/v1/workspaces/{workspaceId}/bookings/{bookingId}",
            method="get",
            headers=headers or {},
            params=params,
            query=query,
        )
