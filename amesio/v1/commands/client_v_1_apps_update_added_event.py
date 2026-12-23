# Copyright (c) Amesio <support@amesio.com>

"""Change an event the app added."""

from ..command import Command

class ClientV1AppsUpdateAddedEventCommand(Command):
    """Change an event the app added.

    See: https://amesio.com/business/docs/api/operation/client.v1.apps.updateAddedEvent
    """

    def __init__(
        self,
        headers: dict[str, str] | None = None,
        params: dict[str, str] | None = None,
        query: dict[str, object] | None = None,
        body: object | None = None,
    ) -> None:
        """Create a new ClientV1AppsUpdateAddedEventCommand.

        Args:
            headers: Extra request headers for this call.
            params: Path parameters.
            query: Query string parameters.
            body: Request body.
        """
        super().__init__(
            path="/v1/apps/added-events/{externalRef}",
            method="patch",
            headers=headers or {},
            params=params,
            query=query,
            body=body,
        )
