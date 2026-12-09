from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteNetworkFirewallTransitGatewayAttachmentRequest(SdkBaseModel):
    transit_gateway_attachment_id: str = Field(alias="TransitGatewayAttachmentId")
    """Required. The unique identifier of the transit gateway attachment to delete."""


class DeleteNetworkFirewallTransitGatewayAttachmentRequestDict(TypedDict):
    transit_gateway_attachment_id: str
