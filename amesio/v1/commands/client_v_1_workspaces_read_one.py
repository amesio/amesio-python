# Copyright (c) Amesio <support@amesio.com>

"""Read a single workspace."""

from ..command import Command

class ClientV1WorkspacesReadOneCommand(Command):
    """Read a single workspace.

    See: https://amesio.com/business/docs/api/operation/client.v1.workspaces.getWorkspace
    """

    def __init__(
        self,
        headers: dict[str, str] | None = None,
        params: dict[str, str] | None = None,
        query: dict[str, object] | None = None,
    ) -> None:
        """Create a new ClientV1WorkspacesReadOneCommand.

        Args:
            headers: Extra request headers for this call.
            params: Path parameters.
            query: Query string parameters.
        """
        super().__init__(
            path="/v1/workspaces/{workspaceId}",
            method="get",
            headers=headers or {},
            params=params,
            query=query,
        )
