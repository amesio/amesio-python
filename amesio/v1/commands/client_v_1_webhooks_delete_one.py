# Copyright (c) Amesio <support@amesio.com>

"""Delete a webhook subscription."""

from ..command import Command

class ClientV1WebhooksDeleteOneCommand(Command):
    """Delete a webhook subscription.

    See: https://amesio.com/business/docs/api/operation/client.v1.webhooks.deleteWebhookSubscription
    """

    def __init__(
        self,
        headers: dict[str, str] | None = None,
        params: dict[str, str] | None = None,
        query: dict[str, object] | None = None,
    ) -> None:
        """Create a new ClientV1WebhooksDeleteOneCommand.

        Args:
            headers: Extra request headers for this call.
            params: Path parameters.
            query: Query string parameters.
        """
        super().__init__(
            path="/v1/integrations/webhooks/{webhookId}",
            method="delete",
            headers=headers or {},
            params=params,
            query=query,
        )
