from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeContainerAssociationRequest(SdkBaseModel):
    container_association_name: Optional[str] = Field(default=UNSET, alias="ContainerAssociationName")
    """The descriptive name of the container association. You must specify the ARN or the name, and you can specify
    both."""

    container_association_arn: Optional[str] = Field(default=UNSET, alias="ContainerAssociationArn")
    """The Amazon Resource Name (ARN) of the container association. You must specify the ARN or the name, and you can
    specify both."""


class DescribeContainerAssociationRequestDict(TypedDict):
    container_association_name: NotRequired[str]
    container_association_arn: NotRequired[str]
