from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_attribute import ContainerAttribute, ContainerAttributeDict


class ContainerMonitoringConfiguration(SdkBaseModel):
    cluster_arn: str = Field(alias="ClusterArn")
    """The ARN of the Amazon ECS or Amazon EKS cluster to monitor. The cluster must be in the same Region and account as
    the container association."""

    attribute_filters: Optional[list[ContainerAttribute]] = Field(default=UNSET, alias="AttributeFilters")
    """Key-value pairs that filter which containers are tracked. For Amazon EKS, you can filter by namespace and
    Kubernetes labels. For Amazon ECS, you can filter by container instance attributes (EC2 launch type only). Attribute
    values can contain wildcard patterns, for example payments-*. Attribute keys must match exactly."""


class ContainerMonitoringConfigurationDict(TypedDict):
    cluster_arn: str
    attribute_filters: NotRequired[list[ContainerAttributeDict]]
