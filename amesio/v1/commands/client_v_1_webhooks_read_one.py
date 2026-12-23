# Copyright (c) Amesio <support@amesio.com>

"""Get a webhook subscription by ID."""

from ..command import Command

class ClientV1WebhooksReadOneCommand(Command):
    """Get a webhook subscription by ID.

    See: https://amesio.com/business/docs/api/operation/client.v1.webhooks.getWebhookSubscription
    """

    def __init__(
        self,
        headers: dict[str, str] | None = None,
        params: dict[str, str] | None = None,
        query: dict[str, object] | None = None,
    ) -> None:
        """Create a new ClientV1WebhooksReadOneCommand.

        Args:
            headers: Extra request headers for this call.
            params: Path parameters.
            query: Query string parameters.
        """
        super().__init__(
            path="/v1/integrations/webhooks/{webhookId}",
            method="get",
            headers=headers or {},
            params=params,
            query=query,
        )
