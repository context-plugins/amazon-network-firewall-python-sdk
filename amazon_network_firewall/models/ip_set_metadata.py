from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IpSetMetadata(SdkBaseModel):
    resolved_cidr_count: Optional[int] = Field(default=UNSET, alias="ResolvedCIDRCount")
    """Describes the total number of CIDR blocks currently in use by the IP set references in a firewall. To determine
    how many CIDR blocks are available for you to use in a firewall, you can call AvailableCIDRCount."""


class IpSetMetadataDict(TypedDict):
    resolved_cidr_count: NotRequired[int]
