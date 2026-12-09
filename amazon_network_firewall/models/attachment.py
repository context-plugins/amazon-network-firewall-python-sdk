from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status import StatusOrStr


class Attachment(SdkBaseModel):
    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The unique identifier of the subnet that you've specified to be used for a firewall endpoint."""

    endpoint_id: Optional[str] = Field(default=UNSET, alias="EndpointId")
    """The identifier of the firewall endpoint that Network Firewall has instantiated in the subnet. You use this to
    identify the firewall endpoint in the VPC route tables, when you redirect the VPC traffic through the endpoint."""

    status: Optional[StatusOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the firewall endpoint instantiation in the subnet. When this value is READY, the endpoint
    is available to handle network traffic. Otherwise, this value reflects its state, for example CREATING or
    DELETING."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """If Network Firewall fails to create or delete the firewall endpoint in the subnet, it populates this with the
    reason for the error or failure and how to resolve it. A FAILED status indicates a non-recoverable state, and a
    ERROR status indicates an issue that you can fix. Depending on the error, it can take as many as 15 minutes to
    populate this field. For more information about the causes for failiure or errors and solutions available for this
    field, see Troubleshooting firewall endpoint failures in the Network Firewall Developer Guide."""

    dns_name: Optional[str] = Field(default=UNSET, alias="DnsName")
    """The DNS name that resolves to the firewall endpoint in the subnet. This is populated for proxy mode firewalls,
    where clients direct traffic to the firewall's proxy using this name."""


class AttachmentDict(TypedDict):
    subnet_id: NotRequired[str]
    endpoint_id: NotRequired[str]
    status: NotRequired[StatusOrStr]
    status_message: NotRequired[str]
    dns_name: NotRequired[str]
