from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stateful_rule_group_override import StatefulRuleGroupOverride, StatefulRuleGroupOverrideDict


class StatefulRuleGroupReference(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """The Amazon Resource Name (ARN) of the stateful rule group."""

    priority: Optional[int] = Field(default=UNSET, alias="Priority")
    """An integer setting that indicates the order in which to run the stateful rule groups in a single FirewallPolicy.
    This setting only applies to firewall policies that specify the STRICT_ORDER rule order in the stateful engine
    options settings. Network Firewall evalutes each stateful rule group against a packet starting with the group that
    has the lowest priority setting. You must ensure that the priority settings are unique within each policy. You can
    change the priority settings of your rule groups at any time. To make it easier to insert rule groups later, number
    them so there's a wide range i"""

    override: Optional[StatefulRuleGroupOverride] = Field(default=UNSET, alias="Override")
    deep_threat_inspection: Optional[bool] = Field(default=UNSET, alias="DeepThreatInspection")
    """Network Firewall plans to augment the active threat defense managed rule group with an additional deep threat
    inspection capability. When this capability is released, Amazon Web Services will analyze service logs of network
    traffic processed by these rule groups to identify threat indicators across customers. Amazon Web Services will use
    these threat indicators to improve the active threat defense managed rule groups and protect the security of Amazon
    Web Services customers and services. Customers can opt-out of deep threat inspection at any time through the Network
    Firewall console or API. Wh"""


class StatefulRuleGroupReferenceDict(TypedDict):
    resource_arn: str
    priority: NotRequired[int]
    override: NotRequired[StatefulRuleGroupOverrideDict]
    deep_threat_inspection: NotRequired[bool]
