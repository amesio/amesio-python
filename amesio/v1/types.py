# Copyright (c) Amesio <support@amesio.com>

"""Type definitions for the Amesio API."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Optional


@dataclass
class ClientV1AppsCancelAddedEventInput:
    """Input for Cancel an event the app added."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None


@dataclass
class ClientV1AppsUpdateAddedEventInput:
    """Input for Change an event the app added."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None
    body: Optional[Any] = None


@dataclass
class ClientV1EventsCreateEventInput:
    """Input for Create a new calendar event."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None
    body: Optional[Any] = None


@dataclass
class ClientV1EventsCreateEventInviteInput:
    """Input for Invite a user to an event."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None
    body: Optional[Any] = None


@dataclass
class ClientV1FinanceReadInvoiceSummaryInput:
    """Input for Get one workspace invoice without the payer."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None


@dataclass
class ClientV1FinanceReadInvoiceSummariesInput:
    """Input for List a workspace&#39;s invoices without the payer (paginated)."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None


@dataclass
class ClientV1FinanceReadWorkspacePaymentsInput:
    """Input for List a workspace&#39;s payments (paginated)."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None


@dataclass
class ClientV1StaffReadTimeOffInput:
    """Input for List the time off the calling app wrote."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None


@dataclass
class ClientV1StaffRemoveTimeOffInput:
    """Input for Withdraw time off the app wrote."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None


@dataclass
class ClientV1StaffUpsertTimeOffInput:
    """Input for Write a staff member&#39;s time off under the app&#39;s own reference."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None
    body: Optional[Any] = None


@dataclass
class ClientV1UsersWhoamiInput:
    """Input for Get the authenticated user identity."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None


@dataclass
class ClientV1WebhooksCreateOneInput:
    """Input for Create a webhook subscription."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None
    body: Optional[Any] = None


@dataclass
class ClientV1WebhooksDeleteOneInput:
    """Input for Delete a webhook subscription."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None


@dataclass
class ClientV1WebhooksReadOneInput:
    """Input for Get a webhook subscription by ID."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None


@dataclass
class ClientV1WebhooksReadDeliveriesInput:
    """Input for List the delivery history of a webhook subscription (paginated)."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None


@dataclass
class ClientV1WebhooksReadManyInput:
    """Input for List all webhook subscriptions."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None


@dataclass
class ClientV1WebhooksReplayDeliveryInput:
    """Input for Send a past delivery to the subscription again."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None


@dataclass
class ClientV1WebhooksRotateSecretInput:
    """Input for Rotate the signing secret of a webhook subscription."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None
    body: Optional[Any] = None


@dataclass
class ClientV1WebhooksTestOneInput:
    """Input for Send a test delivery to a webhook subscription."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None


@dataclass
class ClientV1WebhooksUpdateOneInput:
    """Input for Partial update of a webhook subscription."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None
    body: Optional[Any] = None


@dataclass
class ClientV1WorkspacesApproveBookingInput:
    """Input for Approve a workspace booking."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None
    body: Optional[Any] = None


@dataclass
class ClientV1WorkspacesArchiveClientInput:
    """Input for Archive a client."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None


@dataclass
class ClientV1WorkspacesCancelBookingInput:
    """Input for Cancel a booking of the workspace."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None


@dataclass
class ClientV1WorkspacesCheckInBookingInput:
    """Input for Check a booking in at the front desk."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None


@dataclass
class ClientV1WorkspacesCreateBookingInput:
    """Input for Book a service for a client."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None
    body: Optional[Any] = None


@dataclass
class ClientV1WorkspacesCreateClientInput:
    """Input for Create a workspace client."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None
    body: Optional[Any] = None


@dataclass
class ClientV1WorkspacesReadOneInput:
    """Input for Read a single workspace."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None


@dataclass
class ClientV1WorkspacesListServiceTypesInput:
    """Input for List workspace service types."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None


@dataclass
class ClientV1WorkspacesReadWorkspaceBookingsInput:
    """Input for List bookings for a workspace (paginated)."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None


@dataclass
class ClientV1WorkspacesReadClientBookingsInput:
    """Input for List a client&#39;s bookings."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None


@dataclass
class ClientV1WorkspacesListClientsInput:
    """Input for List workspace clients."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None


@dataclass
class ClientV1WorkspacesListSlotsInput:
    """Input for List the times a service can be booked."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None


@dataclass
class ClientV1WorkspacesReadWorkspaceStaffInput:
    """Input for List the members of a workspace."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None


@dataclass
class ClientV1WorkspacesMarkNoShowInput:
    """Input for Mark a booking as no-show."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None
    body: Optional[Any] = None


@dataclass
class ClientV1WorkspacesReadBookingTimelineInput:
    """Input for Read the history of a booking."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None


@dataclass
class ClientV1WorkspacesReadServiceTypeInput:
    """Input for Read one service."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None


@dataclass
class ClientV1WorkspacesReadWorkspaceBookingInput:
    """Input for Read one booking of a workspace by ID."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None


@dataclass
class ClientV1WorkspacesReadClientInput:
    """Input for Read a workspace client by ID."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None


@dataclass
class ClientV1WorkspacesRejectBookingInput:
    """Input for Reject a workspace booking."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None
    body: Optional[Any] = None


@dataclass
class ClientV1WorkspacesRescheduleBookingInput:
    """Input for Move a booking to a new range."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None
    body: Optional[Any] = None


@dataclass
class ClientV1WorkspacesUpdateClientInput:
    """Input for Change a client."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None
    body: Optional[Any] = None


@dataclass
class ClientV1WorkspacesUpsertClientInput:
    """Input for Find a client by email, phone or external reference, and fill it or create it."""

    headers: dict[str, str]
    params: dict[str, str]
    query: Optional[dict[str, Any]] = None
    body: Optional[Any] = None


