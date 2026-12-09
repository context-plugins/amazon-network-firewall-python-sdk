from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteNetworkFirewallTransitGatewayAttachment(str, Enum):
    NETWORK_FIREWALL_20201112_DELETE_NETWORK_FIREWALL_TRANSIT_GATEWAY_ATTACHMENT = "NetworkFirewall_20201112.DeleteNetworkFirewallTransitGatewayAttachment"

    __str__ = str.__str__


XAmzTargetDeleteNetworkFirewallTransitGatewayAttachmentOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteNetworkFirewallTransitGatewayAttachment | str,
    open_enum_validator(XAmzTargetDeleteNetworkFirewallTransitGatewayAttachment),
]
