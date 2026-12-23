# Copyright (c) Amesio <support@amesio.com>

"""Withdraw time off the app wrote."""

from ..command import Command

class ClientV1StaffRemoveTimeOffCommand(Command):
    """Withdraw time off the app wrote.

    See: https://amesio.com/business/docs/api/operation/client.v1.staff.removeStaffTimeOff
    """

    def __init__(
        self,
        headers: dict[str, str] | None = None,
        params: dict[str, str] | None = None,
        query: dict[str, object] | None = None,
    ) -> None:
        """Create a new ClientV1StaffRemoveTimeOffCommand.

        Args:
            headers: Extra request headers for this call.
            params: Path parameters.
            query: Query string parameters.
        """
        super().__init__(
            path="/v1/workspaces/{workspaceId}/staff/{memberId}/time-off/{externalRef}",
            method="delete",
            headers=headers or {},
            params=params,
            query=query,
        )
