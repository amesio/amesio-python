# Copyright (c) Amesio <support@amesio.com>

"""Invite a user to an event."""

from ..command import Command

class ClientV1EventsCreateEventInviteCommand(Command):
    """Invite a user to an event.

    See: https://amesio.com/business/docs/api/operation/client.v1.events.createEventInvite
    """

    def __init__(
        self,
        headers: dict[str, str] | None = None,
        params: dict[str, str] | None = None,
        query: dict[str, object] | None = None,
        body: object | None = None,
    ) -> None:
        """Create a new ClientV1EventsCreateEventInviteCommand.

        Args:
            headers: Extra request headers for this call.
            params: Path parameters.
            query: Query string parameters.
            body: Request body.
        """
        super().__init__(
            path="/v1/events/{eventId}/invites",
            method="post",
            headers=headers or {},
            params=params,
            query=query,
            body=body,
        )
