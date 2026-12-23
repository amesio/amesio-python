# Copyright (c) Amesio <support@amesio.com>

"""List bookings for a workspace (paginated)."""

from ..command import Command

class ClientV1WorkspacesReadWorkspaceBookingsCommand(Command):
    """List bookings for a workspace (paginated).

    See: https://amesio.com/business/docs/api/operation/client.v1.workspaces.listWorkspaceBookings
    """

    def __init__(
        self,
        headers: dict[str, str] | None = None,
        params: dict[str, str] | None = None,
        query: dict[str, object] | None = None,
    ) -> None:
        """Create a new ClientV1WorkspacesReadWorkspaceBookingsCommand.

        Args:
            headers: Extra request headers for this call.
            params: Path parameters.
            query: Query string parameters.
        """
        super().__init__(
            path="/v1/workspaces/{workspaceId}/bookings",
            method="get",
            headers=headers or {},
            params=params,
            query=query,
        )
