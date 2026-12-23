# Copyright (c) Amesio <support@amesio.com>

"""Change a client."""

from ..command import Command

class ClientV1WorkspacesUpdateClientCommand(Command):
    """Change a client.

    See: https://amesio.com/business/docs/api/operation/client.v1.workspaces.updateClient
    """

    def __init__(
        self,
        headers: dict[str, str] | None = None,
        params: dict[str, str] | None = None,
        query: dict[str, object] | None = None,
        body: object | None = None,
    ) -> None:
        """Create a new ClientV1WorkspacesUpdateClientCommand.

        Args:
            headers: Extra request headers for this call.
            params: Path parameters.
            query: Query string parameters.
            body: Request body.
        """
        super().__init__(
            path="/v1/workspaces/{workspaceId}/clients/{clientId}",
            method="patch",
            headers=headers or {},
            params=params,
            query=query,
            body=body,
        )
