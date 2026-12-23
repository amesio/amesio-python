# Copyright (c) Amesio <support@amesio.com>

"""Cancel a booking of the workspace."""

from ..command import Command

class ClientV1WorkspacesCancelBookingCommand(Command):
    """Cancel a booking of the workspace.

    See: https://amesio.com/business/docs/api/operation/client.v1.workspaces.cancelWorkspaceBooking
    """

    def __init__(
        self,
        headers: dict[str, str] | None = None,
        params: dict[str, str] | None = None,
        query: dict[str, object] | None = None,
    ) -> None:
        """Create a new ClientV1WorkspacesCancelBookingCommand.

        Args:
            headers: Extra request headers for this call.
            params: Path parameters.
            query: Query string parameters.
        """
        super().__init__(
            path="/v1/workspaces/{workspaceId}/bookings/{bookingId}/cancel",
            method="post",
            headers=headers or {},
            params=params,
            query=query,
        )
