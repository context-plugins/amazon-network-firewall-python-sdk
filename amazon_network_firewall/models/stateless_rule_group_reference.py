from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StatelessRuleGroupReference(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """The Amazon Resource Name (ARN) of the stateless rule group."""

    priority: int = Field(alias="Priority")
    """An integer setting that indicates the order in which to run the stateless rule groups in a single FirewallPolicy.
    Network Firewall applies each stateless rule group to a packet starting with the group that has the lowest priority
    setting. You must ensure that the priority settings are unique within each policy."""


class StatelessRuleGroupReferenceDict(TypedDict):
    resource_arn: str
    priority: int
