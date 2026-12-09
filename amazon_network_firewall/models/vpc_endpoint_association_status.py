from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .az_sync_state import AzSyncState, AzSyncStateDict
from .enums.status_vpc_endpoint_association_status import StatusVpcEndpointAssociationStatusOrStr


class VpcEndpointAssociationStatus(SdkBaseModel):
    status: StatusVpcEndpointAssociationStatusOrStr = Field(alias="Status")
    """The readiness of the configured firewall endpoint to handle network traffic."""

    association_sync_state: Optional[dict[str, AzSyncState]] = Field(default=UNSET, alias="AssociationSyncState")
    """The list of the Availability Zone sync states for all subnets that are defined by the firewall."""


class VpcEndpointAssociationStatusDict(TypedDict):
    status: StatusVpcEndpointAssociationStatusOrStr
    association_sync_state: NotRequired[dict[str, AzSyncStateDict]]
