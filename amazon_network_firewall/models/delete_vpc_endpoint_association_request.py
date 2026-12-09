from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteVpcEndpointAssociationRequest(SdkBaseModel):
    vpc_endpoint_association_arn: str = Field(alias="VpcEndpointAssociationArn")
    """The Amazon Resource Name (ARN) of a VPC endpoint association."""


class DeleteVpcEndpointAssociationRequestDict(TypedDict):
    vpc_endpoint_association_arn: str
