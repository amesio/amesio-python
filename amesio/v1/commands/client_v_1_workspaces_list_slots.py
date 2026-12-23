# Copyright (c) Amesio <support@amesio.com>

"""List the times a service can be booked."""

from ..command import Command

class ClientV1WorkspacesListSlotsCommand(Command):
    """List the times a service can be booked.

    See: https://amesio.com/business/docs/api/operation/client.v1.workspaces.listWorkspaceSlots
    """

    def __init__(
        self,
        headers: dict[str, str] | None = None,
        params: dict[str, str] | None = None,
        query: dict[str, object] | None = None,
    ) -> None:
        """Create a new ClientV1WorkspacesListSlotsCommand.

        Args:
            headers: Extra request headers for this call.
            params: Path parameters.
            query: Query string parameters.
        """
        super().__init__(
            path="/v1/workspaces/{workspaceId}/slots",
            method="get",
            headers=headers or {},
            params=params,
            query=query,
        )
