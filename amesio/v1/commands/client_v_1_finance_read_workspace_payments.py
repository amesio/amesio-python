# Copyright (c) Amesio <support@amesio.com>

"""List a workspace&#39;s payments (paginated)."""

from ..command import Command

class ClientV1FinanceReadWorkspacePaymentsCommand(Command):
    """List a workspace&#39;s payments (paginated).

    See: https://amesio.com/business/docs/api/operation/client.v1.finance.listWorkspacePayments
    """

    def __init__(
        self,
        headers: dict[str, str] | None = None,
        params: dict[str, str] | None = None,
        query: dict[str, object] | None = None,
    ) -> None:
        """Create a new ClientV1FinanceReadWorkspacePaymentsCommand.

        Args:
            headers: Extra request headers for this call.
            params: Path parameters.
            query: Query string parameters.
        """
        super().__init__(
            path="/v1/workspaces/{workspaceId}/payments",
            method="get",
            headers=headers or {},
            params=params,
            query=query,
        )
