# Copyright (c) Amesio <support@amesio.com>

"""Find a client by email, phone or external reference, and fill it or create it."""

from ..command import Command

class ClientV1WorkspacesUpsertClientCommand(Command):
    """Find a client by email, phone or external reference, and fill it or create it.

    See: https://amesio.com/business/docs/api/operation/client.v1.workspaces.upsertWorkspaceClient
    """

    def __init__(
        self,
        headers: dict[str, str] | None = None,
        params: dict[str, str] | None = None,
        query: dict[str, object] | None = None,
        body: object | None = None,
    ) -> None:
        """Create a new ClientV1WorkspacesUpsertClientCommand.

        Args:
            headers: Extra request headers for this call.
            params: Path parameters.
            query: Query string parameters.
            body: Request body.
        """
        super().__init__(
            path="/v1/workspaces/{workspaceId}/clients/upsert",
            method="post",
            headers=headers or {},
            params=params,
            query=query,
            body=body,
        )
