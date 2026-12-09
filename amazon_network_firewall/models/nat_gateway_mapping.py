from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class NatGatewayMapping(SdkBaseModel):
    nat_gateway_id: str = Field(alias="NatGatewayId")
    """A unique identifier for the NAT gateway to use with proxy resources."""


class NatGatewayMappingDict(TypedDict):
    nat_gateway_id: str
