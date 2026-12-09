from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .subnet_mapping import SubnetMapping, SubnetMappingDict
from .tag_model import TagModel, TagModelDict


class CreateVpcEndpointAssociationRequest(SdkBaseModel):
    firewall_arn: str = Field(alias="FirewallArn")
    """The Amazon Resource Name (ARN) of the firewall."""

    vpc_id: str = Field(alias="VpcId")
    """The unique identifier of the VPC where you want to create a firewall endpoint."""

    subnet_mapping: SubnetMapping = Field(alias="SubnetMapping")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the VPC endpoint association."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The key:value pairs to associate with the resource."""


class CreateVpcEndpointAssociationRequestDict(TypedDict):
    firewall_arn: str
    vpc_id: str
    subnet_mapping: SubnetMappingDict
    description: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
