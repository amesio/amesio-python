# Copyright (c) Amesio <support@amesio.com>

"""Read the history of a booking."""

from ..command import Command

class ClientV1WorkspacesReadBookingTimelineCommand(Command):
    """Read the history of a booking.

    See: https://amesio.com/business/docs/api/operation/client.v1.workspaces.readBookingTimeline
    """

    def __init__(
        self,
        headers: dict[str, str] | None = None,
        params: dict[str, str] | None = None,
        query: dict[str, object] | None = None,
    ) -> None:
        """Create a new ClientV1WorkspacesReadBookingTimelineCommand.

        Args:
            headers: Extra request headers for this call.
            params: Path parameters.
            query: Query string parameters.
        """
        super().__init__(
            path="/v1/workspaces/{workspaceId}/bookings/{bookingId}/timeline",
            method="get",
            headers=headers or {},
            params=params,
            query=query,
        )
