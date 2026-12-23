# Copyright (c) Amesio <support@amesio.com>

"""List the time off the calling app wrote."""

from ..command import Command

class ClientV1StaffReadTimeOffCommand(Command):
    """List the time off the calling app wrote.

    See: https://amesio.com/business/docs/api/operation/client.v1.staff.listStaffTimeOff
    """

    def __init__(
        self,
        headers: dict[str, str] | None = None,
        params: dict[str, str] | None = None,
        query: dict[str, object] | None = None,
    ) -> None:
        """Create a new ClientV1StaffReadTimeOffCommand.

        Args:
            headers: Extra request headers for this call.
            params: Path parameters.
            query: Query string parameters.
        """
        super().__init__(
            path="/v1/workspaces/{workspaceId}/staff/time-off",
            method="get",
            headers=headers or {},
            params=params,
            query=query,
        )
