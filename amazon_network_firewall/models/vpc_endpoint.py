from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .subnet_mapping import SubnetMapping, SubnetMappingDict


class VpcEndpoint(SdkBaseModel):
    vpc_id: str = Field(alias="VpcId")
    """The unique identifier of the VPC where Network Firewall creates the proxy mode firewall endpoint."""

    subnet_mappings: list[SubnetMapping] = Field(alias="SubnetMappings")
    """The subnets in which Network Firewall creates the firewall endpoint for a proxy mode firewall. Each subnet must
    belong to a different Availability Zone in the VPC."""


class VpcEndpointDict(TypedDict):
    vpc_id: str
    subnet_mappings: list[SubnetMappingDict]
