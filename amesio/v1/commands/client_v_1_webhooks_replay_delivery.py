# Copyright (c) Amesio <support@amesio.com>

"""Send a past delivery to the subscription again."""

from ..command import Command

class ClientV1WebhooksReplayDeliveryCommand(Command):
    """Send a past delivery to the subscription again.

    See: https://amesio.com/business/docs/api/operation/client.v1.webhooks.replayWebhookDelivery
    """

    def __init__(
        self,
        headers: dict[str, str] | None = None,
        params: dict[str, str] | None = None,
        query: dict[str, object] | None = None,
    ) -> None:
        """Create a new ClientV1WebhooksReplayDeliveryCommand.

        Args:
            headers: Extra request headers for this call.
            params: Path parameters.
            query: Query string parameters.
        """
        super().__init__(
            path="/v1/integrations/webhooks/{webhookId}/deliveries/{deliveryId}/replay",
            method="post",
            headers=headers or {},
            params=params,
            query=query,
        )
