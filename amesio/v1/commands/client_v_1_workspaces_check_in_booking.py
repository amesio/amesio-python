# Copyright (c) Amesio <support@amesio.com>

"""Check a booking in at the front desk."""

from ..command import Command

class ClientV1WorkspacesCheckInBookingCommand(Command):
    """Check a booking in at the front desk.

    See: https://amesio.com/business/docs/api/operation/client.v1.workspaces.checkInBooking
    """

    def __init__(
        self,
        headers: dict[str, str] | None = None,
        params: dict[str, str] | None = None,
        query: dict[str, object] | None = None,
    ) -> None:
        """Create a new ClientV1WorkspacesCheckInBookingCommand.

        Args:
            headers: Extra request headers for this call.
            params: Path parameters.
            query: Query string parameters.
        """
        super().__init__(
            path="/v1/workspaces/{workspaceId}/bookings/{bookingId}/check-in",
            method="post",
            headers=headers or {},
            params=params,
            query=query,
        )
