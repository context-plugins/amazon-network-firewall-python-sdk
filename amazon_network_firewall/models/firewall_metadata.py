from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FirewallMetadata(SdkBaseModel):
    firewall_name: Optional[str] = Field(default=UNSET, alias="FirewallName")
    """The descriptive name of the firewall. You can't change the name of a firewall after you create it."""

    firewall_arn: Optional[str] = Field(default=UNSET, alias="FirewallArn")
    """The Amazon Resource Name (ARN) of the firewall."""

    transit_gateway_attachment_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayAttachmentId")
    """The unique identifier of the transit gateway attachment associated with this firewall. This field is only present
    for transit gateway-attached firewalls."""


class FirewallMetadataDict(TypedDict):
    firewall_name: NotRequired[str]
    firewall_arn: NotRequired[str]
    transit_gateway_attachment_id: NotRequired[str]
