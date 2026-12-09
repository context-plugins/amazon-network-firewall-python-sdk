from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.transit_gateway_attachment_status import TransitGatewayAttachmentStatusOrStr


class AcceptNetworkFirewallTransitGatewayAttachmentResponse(SdkBaseModel):
    transit_gateway_attachment_id: str = Field(alias="TransitGatewayAttachmentId")
    """The unique identifier of the transit gateway attachment that was accepted."""

    transit_gateway_attachment_status: TransitGatewayAttachmentStatusOrStr = Field(
        alias="TransitGatewayAttachmentStatus"
    )
    """The current status of the transit gateway attachment. Valid values are: CREATING - The attachment is being
    created DELETING - The attachment is being deleted DELETED - The attachment has been deleted FAILED - The attachment
    creation has failed and cannot be recovered ERROR - The attachment is in an error state that might be recoverable
    READY - The attachment is active and processing traffic PENDING_ACCEPTANCE - The attachment is waiting to be
    accepted REJECTING - The attachment is in the process of being rejected REJECTED - The attachment has been
    rejected"""


class AcceptNetworkFirewallTransitGatewayAttachmentResponseDict(TypedDict):
    transit_gateway_attachment_id: str
    transit_gateway_attachment_status: TransitGatewayAttachmentStatusOrStr
