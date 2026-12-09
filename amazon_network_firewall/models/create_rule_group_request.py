from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .encryption_configuration import EncryptionConfiguration, EncryptionConfigurationDict
from .enums.type_stateless import TypeStatelessOrStr
from .firewall_rule_group import FirewallRuleGroup, FirewallRuleGroupDict
from .ips_rule_group import IpsRuleGroup, IpsRuleGroupDict
from .rule_group import RuleGroup, RuleGroupDict
from .source_metadata import SourceMetadata, SourceMetadataDict
from .summary_configuration import SummaryConfiguration, SummaryConfigurationDict
from .tag_model import TagModel, TagModelDict


class CreateRuleGroupRequest(SdkBaseModel):
    rule_group_name: str = Field(alias="RuleGroupName")
    """The descriptive name of the rule group. You can't change the name of a rule group after you create it."""

    rule_group: Optional[RuleGroup] = Field(default=UNSET, alias="RuleGroup")
    firewall_rule_group: Optional[FirewallRuleGroup] = Field(default=UNSET, alias="FirewallRuleGroup")
    ips_rule_group: Optional[IpsRuleGroup] = Field(default=UNSET, alias="IpsRuleGroup")
    rules: Optional[str] = Field(default=UNSET, alias="Rules")
    """A string containing stateful rule group rules specifications in Suricata flat format, with one rule per line. Use
    this to import your existing Suricata compatible rule groups. You must provide either this rules setting or a
    populated RuleGroup setting, but not both. You can provide your rule group specification in Suricata flat format
    through this setting when you create or update your rule group. The call response returns a RuleGroup object that
    Network Firewall has populated from your string."""

    type_: TypeStatelessOrStr = Field(alias="Type")
    """Indicates the type of the rule group. Valid values are: STATELESS - Stateless rules, for use in a Classic Network
    Firewall policy. STATEFUL - Stateful rules, for use in a Classic Network Firewall policy. FIREWALL - Firewall engine
    rules, for use in a Next Generation policy. IPS - IPS engine rules, for use in a Next Generation policy."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the rule group."""

    capacity: int = Field(alias="Capacity")
    """The maximum operating resources that this rule group can use. Rule group capacity is fixed at creation. When you
    update a rule group, you are limited to this capacity. When you reference a rule group from a firewall policy,
    Network Firewall reserves this capacity for the rule group. You can retrieve the capacity that would be required for
    a rule group before you create the rule group by calling CreateRuleGroup with DryRun set to TRUE. You can't change
    or exceed this capacity when you update the rule group, so leave room for your rule group to grow. Capacity for a
    stateless rule group For a sta"""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The key:value pairs to associate with the resource."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Indicates whether you want Network Firewall to just check the validity of the request, rather than run the
    request. If set to TRUE, Network Firewall checks whether the request can run successfully, but doesn't actually make
    the requested changes. The call returns the value that the request would return if you ran it with dry run set to
    FALSE, but doesn't make additions or changes to your resources. This option allows you to make sure that you have
    the required permissions to run the request and that your request parameters are valid. If set to FALSE, Network
    Firewall makes the requested change"""

    encryption_configuration: Optional[EncryptionConfiguration] = Field(default=UNSET, alias="EncryptionConfiguration")
    source_metadata: Optional[SourceMetadata] = Field(default=UNSET, alias="SourceMetadata")
    analyze_rule_group: Optional[bool] = Field(default=UNSET, alias="AnalyzeRuleGroup")
    """Indicates whether you want Network Firewall to analyze the stateless rules in the rule group for rule behavior
    such as asymmetric routing. If set to TRUE, Network Firewall runs the analysis and then creates the rule group for
    you. To run the stateless rule group analyzer without creating the rule group, set DryRun to TRUE."""

    summary_configuration: Optional[SummaryConfiguration] = Field(default=UNSET, alias="SummaryConfiguration")


class CreateRuleGroupRequestDict(TypedDict):
    rule_group_name: str
    rule_group: NotRequired[RuleGroupDict]
    firewall_rule_group: NotRequired[FirewallRuleGroupDict]
    ips_rule_group: NotRequired[IpsRuleGroupDict]
    rules: NotRequired[str]
    type_: TypeStatelessOrStr
    description: NotRequired[str]
    capacity: int
    tags: NotRequired[list[TagModelDict]]
    dry_run: NotRequired[bool]
    encryption_configuration: NotRequired[EncryptionConfigurationDict]
    source_metadata: NotRequired[SourceMetadataDict]
    analyze_rule_group: NotRequired[bool]
    summary_configuration: NotRequired[SummaryConfigurationDict]
