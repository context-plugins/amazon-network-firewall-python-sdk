from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_usage_summary import CapacityUsageSummary, CapacityUsageSummaryDict
from .enums.configuration_sync_state_summary import ConfigurationSyncStateSummaryOrStr
from .enums.status_firewall_status import StatusFirewallStatusOrStr
from .sync_state import SyncState, SyncStateDict
from .transit_gateway_attachment_sync_state import (
    TransitGatewayAttachmentSyncState,
    TransitGatewayAttachmentSyncStateDict,
)


class FirewallStatus(SdkBaseModel):
    status: StatusFirewallStatusOrStr = Field(alias="Status")
    """The readiness of the configured firewall to handle network traffic across all of the Availability Zones where you
    have it configured. This setting is READY only when the ConfigurationSyncStateSummary value is IN_SYNC and the
    Attachment Status values for all of the configured subnets are READY."""

    configuration_sync_state_summary: ConfigurationSyncStateSummaryOrStr = Field(alias="ConfigurationSyncStateSummary")
    """The configuration sync state for the firewall. This summarizes the Config settings in the SyncStates for this
    firewall status object. When you create a firewall or update its configuration, for example by adding a rule group
    to its firewall policy, Network Firewall distributes the configuration changes to all Availability Zones that have
    subnets defined for the firewall. This summary indicates whether the configuration changes have been applied
    everywhere. This status must be IN_SYNC for the firewall to be ready for use, but it doesn't indicate that the
    firewall is ready. The Status setting in"""

    sync_states: Optional[dict[str, SyncState]] = Field(default=UNSET, alias="SyncStates")
    """Status for the subnets that you've configured in the firewall. This contains one array element per Availability
    Zone where you've configured a subnet in the firewall. These objects provide detailed information for the settings
    ConfigurationSyncStateSummary and Status."""

    capacity_usage_summary: Optional[CapacityUsageSummary] = Field(default=UNSET, alias="CapacityUsageSummary")
    transit_gateway_attachment_sync_state: Optional[TransitGatewayAttachmentSyncState] = Field(
        default=UNSET, alias="TransitGatewayAttachmentSyncState"
    )


class FirewallStatusDict(TypedDict):
    status: StatusFirewallStatusOrStr
    configuration_sync_state_summary: ConfigurationSyncStateSummaryOrStr
    sync_states: NotRequired[dict[str, SyncStateDict]]
    capacity_usage_summary: NotRequired[CapacityUsageSummaryDict]
    transit_gateway_attachment_sync_state: NotRequired[TransitGatewayAttachmentSyncStateDict]
