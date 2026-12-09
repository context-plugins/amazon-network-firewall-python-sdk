from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TransitGatewayAttachmentStatusDeleteNetworkFirewallTransitGatewayAttachmentResponse(str, Enum):
    """The current status of the transit gateway attachment deletion process. Valid values are: CREATING - The
    attachment is being created DELETING - The attachment is being deleted DELETED - The attachment has been deleted
    FAILED - The attachment creation has failed and cannot be recovered ERROR - The attachment is in an error state that
    might be recoverable READY - The attachment is active and processing traffic PENDING_ACCEPTANCE - The attachment is
    waiting to be accepted REJECTING - The attachment is in the process of being rejected REJECTED - The attachment has
    been rejected"""

    CREATING = "CREATING"
    DELETING = "DELETING"
    DELETED = "DELETED"
    FAILED = "FAILED"
    ERROR = "ERROR"
    READY = "READY"
    PENDING_ACCEPTANCE = "PENDING_ACCEPTANCE"
    REJECTING = "REJECTING"
    REJECTED = "REJECTED"

    __str__ = str.__str__


TransitGatewayAttachmentStatusDeleteNetworkFirewallTransitGatewayAttachmentResponseOrStr: TypeAlias = Annotated[
    TransitGatewayAttachmentStatusDeleteNetworkFirewallTransitGatewayAttachmentResponse | str,
    open_enum_validator(TransitGatewayAttachmentStatusDeleteNetworkFirewallTransitGatewayAttachmentResponse),
]
