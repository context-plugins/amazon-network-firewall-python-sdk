from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class IpSet(SdkBaseModel):
    definition: list[str] = Field(alias="Definition")
    """The list of IP addresses and address ranges, in CIDR notation."""


class IpSetDict(TypedDict):
    definition: list[str]
