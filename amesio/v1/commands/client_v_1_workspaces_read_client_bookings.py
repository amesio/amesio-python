# Copyright (c) Amesio <support@amesio.com>

"""List a client&#39;s bookings."""

from ..command import Command

class ClientV1WorkspacesReadClientBookingsCommand(Command):
    """List a client&#39;s bookings.

    See: https://amesio.com/business/docs/api/operation/client.v1.workspaces.listWorkspaceClientBookings
    """

    def __init__(
        self,
        headers: dict[str, str] | None = None,
        params: dict[str, str] | None = None,
        query: dict[str, object] | None = None,
    ) -> None:
        """Create a new ClientV1WorkspacesReadClientBookingsCommand.

        Args:
            headers: Extra request headers for this call.
            params: Path parameters.
            query: Query string parameters.
        """
        super().__init__(
            path="/v1/workspaces/{workspaceId}/clients/{clientId}/bookings",
            method="get",
            headers=headers or {},
            params=params,
            query=query,
        )
