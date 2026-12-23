# Copyright (c) Amesio <support@amesio.com>

"""Archive a client."""

from ..command import Command

class ClientV1WorkspacesArchiveClientCommand(Command):
    """Archive a client.

    See: https://amesio.com/business/docs/api/operation/client.v1.workspaces.archiveClient
    """

    def __init__(
        self,
        headers: dict[str, str] | None = None,
        params: dict[str, str] | None = None,
        query: dict[str, object] | None = None,
    ) -> None:
        """Create a new ClientV1WorkspacesArchiveClientCommand.

        Args:
            headers: Extra request headers for this call.
            params: Path parameters.
            query: Query string parameters.
        """
        super().__init__(
            path="/v1/workspaces/{workspaceId}/clients/{clientId}",
            method="delete",
            headers=headers or {},
            params=params,
            query=query,
        )
