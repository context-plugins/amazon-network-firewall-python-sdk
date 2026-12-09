from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .container_monitoring_configuration import ContainerMonitoringConfiguration, ContainerMonitoringConfigurationDict
from .enums.status_variant_tirdpg import StatusVariantTirdpgOrStr
from .enums.type_variant_hehysz import TypeVariantHehyszOrStr
from .tag_model import TagModel, TagModelDict


class DescribeContainerAssociationResponse(SdkBaseModel):
    container_association_name: Optional[str] = Field(default=UNSET, alias="ContainerAssociationName")
    """The descriptive name of the container association."""

    container_association_arn: Optional[str] = Field(default=UNSET, alias="ContainerAssociationArn")
    """The Amazon Resource Name (ARN) of the container association."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the container association."""

    type_: Optional[TypeVariantHehyszOrStr] = Field(default=UNSET, alias="Type")
    """The container type. Valid values: ECS - Amazon Elastic Container Service EKS - Amazon Elastic Kubernetes
    Service"""

    container_monitoring_configurations: Optional[list[ContainerMonitoringConfiguration]] = Field(
        default=UNSET, alias="ContainerMonitoringConfigurations"
    )
    """The monitoring configurations for the container association."""

    status: Optional[StatusVariantTirdpgOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the container association."""

    resolved_cidr_count: Optional[int] = Field(default=UNSET, alias="ResolvedCidrCount")
    """The number of CIDR blocks resolved from the monitored containers."""

    last_updated_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedTime")
    """The most recent time that Network Firewall updated the container association."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The key:value pairs to associate with the resource."""

    update_token: Optional[str] = Field(default=UNSET, alias="UpdateToken")
    """A token used for optimistic locking. Network Firewall returns a token to your requests that access the container
    association. The token marks the state of the container association resource at the time of the request. To make
    changes to the container association, you provide the token in your request. Network Firewall uses the token to
    ensure that the container association hasn't changed since you last retrieved it. If it has changed, the operation
    fails with an InvalidTokenException. If this happens, retrieve the container association again to get a current copy
    of it with a current token. Re"""


class DescribeContainerAssociationResponseDict(TypedDict):
    container_association_name: NotRequired[str]
    container_association_arn: NotRequired[str]
    description: NotRequired[str]
    type_: NotRequired[TypeVariantHehyszOrStr]
    container_monitoring_configurations: NotRequired[list[ContainerMonitoringConfigurationDict]]
    status: NotRequired[StatusVariantTirdpgOrStr]
    resolved_cidr_count: NotRequired[int]
    last_updated_time: NotRequired[RFC3339DateTime]
    tags: NotRequired[list[TagModelDict]]
    update_token: NotRequired[str]
