from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.ip_address_type import IpAddressTypeOrStr


class SubnetMapping(SdkBaseModel):
    subnet_id: str = Field(alias="SubnetId")
    """The unique identifier for the subnet."""

    ip_address_type: Optional[IpAddressTypeOrStr] = Field(default=UNSET, alias="IPAddressType")
    """The subnet's IP address type. You can't change the IP address type after you create the subnet."""


class SubnetMappingDict(TypedDict):
    subnet_id: str
    ip_address_type: NotRequired[IpAddressTypeOrStr]
