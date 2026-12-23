# Copyright (c) Amesio <support@amesio.com>

"""Cancel an event the app added."""

from ..command import Command

class ClientV1AppsCancelAddedEventCommand(Command):
    """Cancel an event the app added.

    See: https://amesio.com/business/docs/api/operation/client.v1.apps.cancelAddedEvent
    """

    def __init__(
        self,
        headers: dict[str, str] | None = None,
        params: dict[str, str] | None = None,
        query: dict[str, object] | None = None,
    ) -> None:
        """Create a new ClientV1AppsCancelAddedEventCommand.

        Args:
            headers: Extra request headers for this call.
            params: Path parameters.
            query: Query string parameters.
        """
        super().__init__(
            path="/v1/apps/added-events/{externalRef}",
            method="delete",
            headers=headers or {},
            params=params,
            query=query,
        )
