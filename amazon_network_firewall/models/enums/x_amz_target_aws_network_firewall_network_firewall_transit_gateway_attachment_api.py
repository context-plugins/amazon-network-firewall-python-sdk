from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsNetworkFirewallNetworkFirewallTransitGatewayAttachmentApi(str, Enum):
    NETWORK_FIREWALL_20201112_ACCEPT_NETWORK_FIREWALL_TRANSIT_GATEWAY_ATTACHMENT = "NetworkFirewall_20201112.AcceptNetworkFirewallTransitGatewayAttachment"

    __str__ = str.__str__


XAmzTargetAwsNetworkFirewallNetworkFirewallTransitGatewayAttachmentApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsNetworkFirewallNetworkFirewallTransitGatewayAttachmentApi | str,
    open_enum_validator(XAmzTargetAwsNetworkFirewallNetworkFirewallTransitGatewayAttachmentApi),
]
