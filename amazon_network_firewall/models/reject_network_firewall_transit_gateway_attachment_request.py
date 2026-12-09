from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RejectNetworkFirewallTransitGatewayAttachmentRequest(SdkBaseModel):
    transit_gateway_attachment_id: str = Field(alias="TransitGatewayAttachmentId")
    """Required. The unique identifier of the transit gateway attachment to reject. This ID is returned in the response
    when creating a transit gateway-attached firewall."""


class RejectNetworkFirewallTransitGatewayAttachmentRequestDict(TypedDict):
    transit_gateway_attachment_id: str
