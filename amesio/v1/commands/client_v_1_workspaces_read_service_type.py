# Copyright (c) Amesio <support@amesio.com>

"""Read one service."""

from ..command import Command

class ClientV1WorkspacesReadServiceTypeCommand(Command):
    """Read one service.

    See: https://amesio.com/business/docs/api/operation/client.v1.workspaces.readServiceType
    """

    def __init__(
        self,
        headers: dict[str, str] | None = None,
        params: dict[str, str] | None = None,
        query: dict[str, object] | None = None,
    ) -> None:
        """Create a new ClientV1WorkspacesReadServiceTypeCommand.

        Args:
            headers: Extra request headers for this call.
            params: Path parameters.
            query: Query string parameters.
        """
        super().__init__(
            path="/v1/workspaces/{workspaceId}/service-types/{serviceTypeId}",
            method="get",
            headers=headers or {},
            params=params,
            query=query,
        )
