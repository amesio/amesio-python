# Copyright (c) Amesio <support@amesio.com>

"""Reject a workspace booking."""

from ..command import Command

class ClientV1WorkspacesRejectBookingCommand(Command):
    """Reject a workspace booking.

    See: https://amesio.com/business/docs/api/operation/client.v1.workspaces.rejectBooking
    """

    def __init__(
        self,
        headers: dict[str, str] | None = None,
        params: dict[str, str] | None = None,
        query: dict[str, object] | None = None,
        body: object | None = None,
    ) -> None:
        """Create a new ClientV1WorkspacesRejectBookingCommand.

        Args:
            headers: Extra request headers for this call.
            params: Path parameters.
            query: Query string parameters.
            body: Request body.
        """
        super().__init__(
            path="/v1/workspaces/{workspaceId}/bookings/{bookingId}/reject",
            method="post",
            headers=headers or {},
            params=params,
            query=query,
            body=body,
        )
