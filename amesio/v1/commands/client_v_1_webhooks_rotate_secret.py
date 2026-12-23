# Copyright (c) Amesio <support@amesio.com>

"""Rotate the signing secret of a webhook subscription."""

from ..command import Command

class ClientV1WebhooksRotateSecretCommand(Command):
    """Rotate the signing secret of a webhook subscription.

    See: https://amesio.com/business/docs/api/operation/client.v1.webhooks.rotateWebhookSecret
    """

    def __init__(
        self,
        headers: dict[str, str] | None = None,
        params: dict[str, str] | None = None,
        query: dict[str, object] | None = None,
        body: object | None = None,
    ) -> None:
        """Create a new ClientV1WebhooksRotateSecretCommand.

        Args:
            headers: Extra request headers for this call.
            params: Path parameters.
            query: Query string parameters.
            body: Request body.
        """
        super().__init__(
            path="/v1/integrations/webhooks/{webhookId}/rotate-secret",
            method="post",
            headers=headers or {},
            params=params,
            query=query,
            body=body,
        )
