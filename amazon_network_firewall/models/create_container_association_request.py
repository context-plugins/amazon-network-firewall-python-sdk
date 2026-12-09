from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_monitoring_configuration import ContainerMonitoringConfiguration, ContainerMonitoringConfigurationDict
from .enums.type_aws_network_firewall_container_association_api import (
    TypeAwsNetworkFirewallContainerAssociationApiOrStr,
)
from .tag_model import TagModel, TagModelDict


class CreateContainerAssociationRequest(SdkBaseModel):
    container_association_name: str = Field(alias="ContainerAssociationName")
    """The descriptive name of the container association. You can't change the name of a container association after you
    create it."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the container association."""

    type_: TypeAwsNetworkFirewallContainerAssociationApiOrStr = Field(alias="Type")
    """The type of containers to monitor. You can't change the container type after creation. Valid values: ECS - Amazon
    Elastic Container Service EKS - Amazon Elastic Kubernetes Service"""

    container_monitoring_configurations: list[ContainerMonitoringConfiguration] = Field(
        alias="ContainerMonitoringConfigurations"
    )
    """The monitoring configurations for the container association. Each configuration specifies an Amazon ECS or Amazon
    EKS cluster to monitor and optional attribute filters to narrow which containers are tracked."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The key:value pairs to associate with the resource."""


class CreateContainerAssociationRequestDict(TypedDict):
    container_association_name: str
    description: NotRequired[str]
    type_: TypeAwsNetworkFirewallContainerAssociationApiOrStr
    container_monitoring_configurations: list[ContainerMonitoringConfigurationDict]
    tags: NotRequired[list[TagModelDict]]
