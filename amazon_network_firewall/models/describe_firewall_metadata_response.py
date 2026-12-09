from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .availability_zone_metadata import AvailabilityZoneMetadata, AvailabilityZoneMetadataDict
from .enums.status_firewall_status import StatusFirewallStatusOrStr


class DescribeFirewallMetadataResponse(SdkBaseModel):
    firewall_arn: Optional[str] = Field(default=UNSET, alias="FirewallArn")
    """The Amazon Resource Name (ARN) of the firewall."""

    firewall_policy_arn: Optional[str] = Field(default=UNSET, alias="FirewallPolicyArn")
    """The Amazon Resource Name (ARN) of the firewall policy."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the firewall."""

    status: Optional[StatusFirewallStatusOrStr] = Field(default=UNSET, alias="Status")
    """The readiness of the configured firewall to handle network traffic across all of the Availability Zones where you
    have it configured. This setting is READY only when the ConfigurationSyncStateSummary value is IN_SYNC and the
    Attachment Status values for all of the configured subnets are READY."""

    supported_availability_zones: Optional[dict[str, AvailabilityZoneMetadata]] = Field(
        default=UNSET, alias="SupportedAvailabilityZones"
    )
    """The Availability Zones that the firewall currently supports. This includes all Availability Zones for which the
    firewall has a subnet defined."""

    transit_gateway_attachment_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayAttachmentId")
    """The unique identifier of the transit gateway attachment associated with this firewall. This field is only present
    for transit gateway-attached firewalls."""


class DescribeFirewallMetadataResponseDict(TypedDict):
    firewall_arn: NotRequired[str]
    firewall_policy_arn: NotRequired[str]
    description: NotRequired[str]
    status: NotRequired[StatusFirewallStatusOrStr]
    supported_availability_zones: NotRequired[dict[str, AvailabilityZoneMetadataDict]]
    transit_gateway_attachment_id: NotRequired[str]
