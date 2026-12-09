from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.ip_address_type_aws_network_firewall_operations_api import IpAddressTypeAwsNetworkFirewallOperationsApiOrStr


class AvailabilityZoneMetadata(SdkBaseModel):
    ip_address_type: Optional[IpAddressTypeAwsNetworkFirewallOperationsApiOrStr] = Field(
        default=UNSET, alias="IPAddressType"
    )
    """The IP address type of the Firewall subnet in the Availability Zone. You can't change the IP address type after
    you create the subnet."""


class AvailabilityZoneMetadataDict(TypedDict):
    ip_address_type: NotRequired[IpAddressTypeAwsNetworkFirewallOperationsApiOrStr]
