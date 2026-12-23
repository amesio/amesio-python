# Copyright (c) Amesio <support@amesio.com>

"""List the delivery history of a webhook subscription (paginated)."""

from ..command import Command

class ClientV1WebhooksReadDeliveriesCommand(Command):
    """List the delivery history of a webhook subscription (paginated).

    See: https://amesio.com/business/docs/api/operation/client.v1.webhooks.listWebhookDeliveries
    """

    def __init__(
        self,
        headers: dict[str, str] | None = None,
        params: dict[str, str] | None = None,
        query: dict[str, object] | None = None,
    ) -> None:
        """Create a new ClientV1WebhooksReadDeliveriesCommand.

        Args:
            headers: Extra request headers for this call.
            params: Path parameters.
            query: Query string parameters.
        """
        super().__init__(
            path="/v1/integrations/webhooks/{webhookId}/deliveries",
            method="get",
            headers=headers or {},
            params=params,
            query=query,
        )
