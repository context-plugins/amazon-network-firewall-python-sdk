from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RejectNetworkFirewallTransitGatewayAttachmentErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RejectNetworkFirewallTransitGatewayAttachmentError:
    def map(self, status_code: int, content: bytes) -> RejectNetworkFirewallTransitGatewayAttachmentErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


reject_network_firewall_transit_gateway_attachment_error_mapper: Final[
    ErrorMapper[RejectNetworkFirewallTransitGatewayAttachmentErrorBody]
] = _RejectNetworkFirewallTransitGatewayAttachmentError()
