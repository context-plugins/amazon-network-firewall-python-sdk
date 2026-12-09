from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ip_set_metadata import IpSetMetadata, IpSetMetadataDict


class CidrSummary(SdkBaseModel):
    available_cidr_count: Optional[int] = Field(default=UNSET, alias="AvailableCIDRCount")
    """The number of CIDR blocks available for use by the IP set references in a firewall."""

    utilized_cidr_count: Optional[int] = Field(default=UNSET, alias="UtilizedCIDRCount")
    """The number of CIDR blocks used by the IP set references in a firewall."""

    ip_set_references: Optional[dict[str, IpSetMetadata]] = Field(default=UNSET, alias="IPSetReferences")
    """The list of the IP set references used by a firewall."""


class CidrSummaryDict(TypedDict):
    available_cidr_count: NotRequired[int]
    utilized_cidr_count: NotRequired[int]
    ip_set_references: NotRequired[dict[str, IpSetMetadataDict]]
