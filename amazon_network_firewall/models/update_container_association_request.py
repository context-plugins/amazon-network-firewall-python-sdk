from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_monitoring_configuration import ContainerMonitoringConfiguration, ContainerMonitoringConfigurationDict
from .enums.type_update_container_association_request import TypeUpdateContainerAssociationRequestOrStr
from .tag_model import TagModel, TagModelDict


class UpdateContainerAssociationRequest(SdkBaseModel):
    container_association_name: Optional[str] = Field(default=UNSET, alias="ContainerAssociationName")
    """The descriptive name of the container association. You must specify the ARN or the name, and you can specify
    both."""

    container_association_arn: Optional[str] = Field(default=UNSET, alias="ContainerAssociationArn")
    """The Amazon Resource Name (ARN) of the container association. You must specify the ARN or the name, and you can
    specify both."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the container association. When omitted, the existing description remains unchanged. To clear
    the description, pass an empty string."""

    type_: TypeUpdateContainerAssociationRequestOrStr = Field(alias="Type")
    """The container type. This value must match the existing type and can't be changed. Valid values: ECS - Amazon
    Elastic Container Service EKS - Amazon Elastic Kubernetes Service"""

    container_monitoring_configurations: list[ContainerMonitoringConfiguration] = Field(
        alias="ContainerMonitoringConfigurations"
    )
    """The updated monitoring configurations for the container association. Each configuration specifies an Amazon ECS
    or Amazon EKS cluster to monitor and optional attribute filters."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The key:value pairs to associate with the resource."""

    update_token: str = Field(alias="UpdateToken")
    """A token used for optimistic locking. Network Firewall returns a token to your requests that access the container
    association. The token marks the state of the container association resource at the time of the request. To make
    changes to the container association, you provide the token in your request. Network Firewall uses the token to
    ensure that the container association hasn't changed since you last retrieved it. If it has changed, the operation
    fails with an InvalidTokenException. If this happens, retrieve the container association again to get a current copy
    of it with a current token. Re"""


class UpdateContainerAssociationRequestDict(TypedDict):
    container_association_name: NotRequired[str]
    container_association_arn: NotRequired[str]
    description: NotRequired[str]
    type_: TypeUpdateContainerAssociationRequestOrStr
    container_monitoring_configurations: list[ContainerMonitoringConfigurationDict]
    tags: NotRequired[list[TagModelDict]]
    update_token: str
