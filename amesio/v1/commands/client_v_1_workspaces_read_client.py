# Copyright (c) Amesio <support@amesio.com>

"""Read a workspace client by ID."""

from ..command import Command

class ClientV1WorkspacesReadClientCommand(Command):
    """Read a workspace client by ID.

    See: https://amesio.com/business/docs/api/operation/client.v1.workspaces.readWorkspaceClient
    """

    def __init__(
        self,
        headers: dict[str, str] | None = None,
        params: dict[str, str] | None = None,
        query: dict[str, object] | None = None,
    ) -> None:
        """Create a new ClientV1WorkspacesReadClientCommand.

        Args:
            headers: Extra request headers for this call.
            params: Path parameters.
            query: Query string parameters.
        """
        super().__init__(
            path="/v1/workspaces/{workspaceId}/clients/{clientId}",
            method="get",
            headers=headers or {},
            params=params,
            query=query,
        )
