# Copyright (c) Amesio <support@amesio.com>

"""Write a staff member&#39;s time off under the app&#39;s own reference."""

from ..command import Command

class ClientV1StaffUpsertTimeOffCommand(Command):
    """Write a staff member&#39;s time off under the app&#39;s own reference.

    See: https://amesio.com/business/docs/api/operation/client.v1.staff.upsertStaffTimeOff
    """

    def __init__(
        self,
        headers: dict[str, str] | None = None,
        params: dict[str, str] | None = None,
        query: dict[str, object] | None = None,
        body: object | None = None,
    ) -> None:
        """Create a new ClientV1StaffUpsertTimeOffCommand.

        Args:
            headers: Extra request headers for this call.
            params: Path parameters.
            query: Query string parameters.
            body: Request body.
        """
        super().__init__(
            path="/v1/workspaces/{workspaceId}/staff/{memberId}/time-off/{externalRef}",
            method="put",
            headers=headers or {},
            params=params,
            query=query,
            body=body,
        )
