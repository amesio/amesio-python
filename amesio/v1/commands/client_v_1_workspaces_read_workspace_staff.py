# Copyright (c) Amesio <support@amesio.com>

"""List the members of a workspace."""

from ..command import Command

class ClientV1WorkspacesReadWorkspaceStaffCommand(Command):
    """List the members of a workspace.

    See: https://amesio.com/business/docs/api/operation/client.v1.workspaces.listWorkspaceStaff
    """

    def __init__(
        self,
        headers: dict[str, str] | None = None,
        params: dict[str, str] | None = None,
        query: dict[str, object] | None = None,
    ) -> None:
        """Create a new ClientV1WorkspacesReadWorkspaceStaffCommand.

        Args:
            headers: Extra request headers for this call.
            params: Path parameters.
            query: Query string parameters.
        """
        super().__init__(
            path="/v1/workspaces/{workspaceId}/staff",
            method="get",
            headers=headers or {},
            params=params,
            query=query,
        )
