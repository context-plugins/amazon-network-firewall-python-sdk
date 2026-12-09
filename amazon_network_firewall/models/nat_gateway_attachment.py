from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_nat_gateway_attachment import StatusNatGatewayAttachmentOrStr


class NatGatewayAttachment(SdkBaseModel):
    nat_gateway_id: str = Field(alias="NatGatewayId")
    """A unique identifier for the NAT gateway to use with proxy resources."""

    status: StatusNatGatewayAttachmentOrStr = Field(alias="Status")
    """The current status of the NAT gateway attachment. When this value is READY, the attachment is available to proxy
    traffic. Otherwise, this value reflects its state, for example CREATING or DELETING."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """If Network Firewall encounters an issue with the NAT gateway attachment, it populates this with an explanation of
    the problem."""

    dns_name: Optional[str] = Field(default=UNSET, alias="DnsName")
    """The DNS name that resolves to the firewall's proxy for traffic sent through this NAT gateway attachment."""


class NatGatewayAttachmentDict(TypedDict):
    nat_gateway_id: str
    status: StatusNatGatewayAttachmentOrStr
    status_message: NotRequired[str]
    dns_name: NotRequired[str]
