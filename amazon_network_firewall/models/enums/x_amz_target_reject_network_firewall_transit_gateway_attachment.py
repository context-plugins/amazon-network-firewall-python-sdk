from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRejectNetworkFirewallTransitGatewayAttachment(str, Enum):
    NETWORK_FIREWALL_20201112_REJECT_NETWORK_FIREWALL_TRANSIT_GATEWAY_ATTACHMENT = "NetworkFirewall_20201112.RejectNetworkFirewallTransitGatewayAttachment"

    __str__ = str.__str__


XAmzTargetRejectNetworkFirewallTransitGatewayAttachmentOrStr: TypeAlias = Annotated[
    XAmzTargetRejectNetworkFirewallTransitGatewayAttachment | str,
    open_enum_validator(XAmzTargetRejectNetworkFirewallTransitGatewayAttachment),
]
