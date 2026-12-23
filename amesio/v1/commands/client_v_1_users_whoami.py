# Copyright (c) Amesio <support@amesio.com>

"""Get the authenticated user identity."""

from ..command import Command

class ClientV1UsersWhoamiCommand(Command):
    """Get the authenticated user identity.

    See: https://amesio.com/business/docs/api/operation/client.v1.users.whoAmI
    """

    def __init__(
        self,
        headers: dict[str, str] | None = None,
        params: dict[str, str] | None = None,
        query: dict[str, object] | None = None,
    ) -> None:
        """Create a new ClientV1UsersWhoamiCommand.

        Args:
            headers: Extra request headers for this call.
            params: Path parameters.
            query: Query string parameters.
        """
        super().__init__(
            path="/v1/auth/whoami",
            method="get",
            headers=headers or {},
            params=params,
            query=query,
        )
