from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_delete_container_association_response import StatusDeleteContainerAssociationResponseOrStr


class DeleteContainerAssociationResponse(SdkBaseModel):
    container_association_name: Optional[str] = Field(default=UNSET, alias="ContainerAssociationName")
    """The descriptive name of the container association."""

    container_association_arn: Optional[str] = Field(default=UNSET, alias="ContainerAssociationArn")
    """The Amazon Resource Name (ARN) of the container association."""

    status: Optional[StatusDeleteContainerAssociationResponseOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the container association. After deletion is initiated, the status is DELETING."""


class DeleteContainerAssociationResponseDict(TypedDict):
    container_association_name: NotRequired[str]
    container_association_arn: NotRequired[str]
    status: NotRequired[StatusDeleteContainerAssociationResponseOrStr]
