# Copyright (c) Amesio <support@amesio.com>

"""Get one workspace invoice without the payer."""

from ..command import Command

class ClientV1FinanceReadInvoiceSummaryCommand(Command):
    """Get one workspace invoice without the payer.

    See: https://amesio.com/business/docs/api/operation/client.v1.finance.getWorkspaceInvoiceSummary
    """

    def __init__(
        self,
        headers: dict[str, str] | None = None,
        params: dict[str, str] | None = None,
        query: dict[str, object] | None = None,
    ) -> None:
        """Create a new ClientV1FinanceReadInvoiceSummaryCommand.

        Args:
            headers: Extra request headers for this call.
            params: Path parameters.
            query: Query string parameters.
        """
        super().__init__(
            path="/v1/workspaces/{workspaceId}/invoice-summaries/{invoiceId}",
            method="get",
            headers=headers or {},
            params=params,
            query=query,
        )
