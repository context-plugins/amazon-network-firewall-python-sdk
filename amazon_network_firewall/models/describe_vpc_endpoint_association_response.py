from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpc_endpoint_association import VpcEndpointAssociation, VpcEndpointAssociationDict
from .vpc_endpoint_association_status import VpcEndpointAssociationStatus, VpcEndpointAssociationStatusDict


class DescribeVpcEndpointAssociationResponse(SdkBaseModel):
    vpc_endpoint_association: Optional[VpcEndpointAssociation] = Field(default=UNSET, alias="VpcEndpointAssociation")
    vpc_endpoint_association_status: Optional[VpcEndpointAssociationStatus] = Field(
        default=UNSET, alias="VpcEndpointAssociationStatus"
    )


class DescribeVpcEndpointAssociationResponseDict(TypedDict):
    vpc_endpoint_association: NotRequired[VpcEndpointAssociationDict]
    vpc_endpoint_association_status: NotRequired[VpcEndpointAssociationStatusDict]
