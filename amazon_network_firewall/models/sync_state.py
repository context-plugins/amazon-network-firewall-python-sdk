from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attachment import Attachment, AttachmentDict
from .nat_gateway_attachment import NatGatewayAttachment, NatGatewayAttachmentDict
from .per_object_status import PerObjectStatus, PerObjectStatusDict


class SyncState(SdkBaseModel):
    attachment: Optional[Attachment] = Field(default=UNSET, alias="Attachment")
    config: Optional[dict[str, PerObjectStatus]] = Field(default=UNSET, alias="Config")
    """The configuration status of the firewall endpoint in a single VPC subnet. Network Firewall provides each endpoint
    with the rules that are configured in the firewall policy. Each time you add a subnet or modify the associated
    firewall policy, Network Firewall synchronizes the rules in the endpoint, so it can properly filter network
    traffic."""

    nat_gateway_attachments: Optional[list[NatGatewayAttachment]] = Field(default=UNSET, alias="NatGatewayAttachments")
    """The status of the NAT gateway attachments for a proxy mode firewall in the Availability Zone. This reflects the
    attachment of the firewall to each NAT gateway that proxies its traffic."""


class SyncStateDict(TypedDict):
    attachment: NotRequired[AttachmentDict]
    config: NotRequired[dict[str, PerObjectStatusDict]]
    nat_gateway_attachments: NotRequired[list[NatGatewayAttachmentDict]]
