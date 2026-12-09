from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.transit_gateway_attachment_status import TransitGatewayAttachmentStatusOrStr


class TransitGatewayAttachmentSyncState(SdkBaseModel):
    attachment_id: Optional[str] = Field(default=UNSET, alias="AttachmentId")
    """The unique identifier of the transit gateway attachment."""

    transit_gateway_attachment_status: Optional[TransitGatewayAttachmentStatusOrStr] = Field(
        default=UNSET, alias="TransitGatewayAttachmentStatus"
    )
    """The current status of the transit gateway attachment. Valid values are: CREATING - The attachment is being
    created DELETING - The attachment is being deleted DELETED - The attachment has been deleted FAILED - The attachment
    creation has failed and cannot be recovered ERROR - The attachment is in an error state that might be recoverable
    READY - The attachment is active and processing traffic PENDING_ACCEPTANCE - The attachment is waiting to be
    accepted REJECTING - The attachment is in the process of being rejected REJECTED - The attachment has been
    rejected"""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """A message providing additional information about the current status, particularly useful when the transit gateway
    attachment is in a non-READY state. Valid values are: CREATING - The attachment is being created DELETING - The
    attachment is being deleted DELETED - The attachment has been deleted FAILED - The attachment creation has failed
    and cannot be recovered ERROR - The attachment is in an error state that might be recoverable READY - The attachment
    is active and processing traffic PENDING_ACCEPTANCE - The attachment is waiting to be accepted REJECTING - The
    attachment is in the process of"""


class TransitGatewayAttachmentSyncStateDict(TypedDict):
    attachment_id: NotRequired[str]
    transit_gateway_attachment_status: NotRequired[TransitGatewayAttachmentStatusOrStr]
    status_message: NotRequired[str]
