from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VpcEndpointAssociationMetadata(SdkBaseModel):
    vpc_endpoint_association_arn: Optional[str] = Field(default=UNSET, alias="VpcEndpointAssociationArn")
    """The Amazon Resource Name (ARN) of a VPC endpoint association."""


class VpcEndpointAssociationMetadataDict(TypedDict):
    vpc_endpoint_association_arn: NotRequired[str]
