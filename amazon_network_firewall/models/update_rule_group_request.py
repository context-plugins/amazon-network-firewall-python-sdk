from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .encryption_configuration import EncryptionConfiguration, EncryptionConfigurationDict
from .enums.type_stateful import TypeStatefulOrStr
from .firewall_rule_group import FirewallRuleGroup, FirewallRuleGroupDict
from .ips_rule_group import IpsRuleGroup, IpsRuleGroupDict
from .rule_group import RuleGroup, RuleGroupDict
from .source_metadata import SourceMetadata, SourceMetadataDict
from .summary_configuration import SummaryConfiguration, SummaryConfigurationDict


class UpdateRuleGroupRequest(SdkBaseModel):
    update_token: str = Field(alias="UpdateToken")
    """A token used for optimistic locking. Network Firewall returns a token to your requests that access the rule
    group. The token marks the state of the rule group resource at the time of the request. To make changes to the rule
    group, you provide the token in your request. Network Firewall uses the token to ensure that the rule group hasn't
    changed since you last retrieved it. If it has changed, the operation fails with an InvalidTokenException. If this
    happens, retrieve the rule group again to get a current copy of it with a current token. Reapply your changes as
    needed, then try the operation ag"""

    rule_group_arn: Optional[str] = Field(default=UNSET, alias="RuleGroupArn")
    """The Amazon Resource Name (ARN) of the rule group. You must specify the ARN or the name, and you can specify
    both."""

    rule_group_name: Optional[str] = Field(default=UNSET, alias="RuleGroupName")
    """The descriptive name of the rule group. You can't change the name of a rule group after you create it. You must
    specify the ARN or the name, and you can specify both."""

    rule_group: Optional[RuleGroup] = Field(default=UNSET, alias="RuleGroup")
    firewall_rule_group: Optional[FirewallRuleGroup] = Field(default=UNSET, alias="FirewallRuleGroup")
    ips_rule_group: Optional[IpsRuleGroup] = Field(default=UNSET, alias="IpsRuleGroup")
    rules: Optional[str] = Field(default=UNSET, alias="Rules")
    """A string containing stateful rule group rules specifications in Suricata flat format, with one rule per line. Use
    this to import your existing Suricata compatible rule groups. You must provide either this rules setting or a
    populated RuleGroup setting, but not both. You can provide your rule group specification in Suricata flat format
    through this setting when you create or update your rule group. The call response returns a RuleGroup object that
    Network Firewall has populated from your string."""

    type_: Optional[TypeStatefulOrStr] = Field(default=UNSET, alias="Type")
    """Indicates the type of the rule group. Valid values are: STATELESS - Stateless rules, for use in a Classic Network
    Firewall policy. STATEFUL - Stateful rules, for use in a Classic Network Firewall policy. FIREWALL - Firewall engine
    rules, for use in a Next Generation policy. IPS - IPS engine rules, for use in a Next Generation policy. This
    setting is required for requests that do not include the RuleGroupARN."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the rule group."""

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
    such as asymmetric routing. If set to TRUE, Network Firewall runs the analysis and then updates the rule group for
    you. To run the stateless rule group analyzer without updating the rule group, set DryRun to TRUE."""

    summary_configuration: Optional[SummaryConfiguration] = Field(default=UNSET, alias="SummaryConfiguration")


class UpdateRuleGroupRequestDict(TypedDict):
    update_token: str
    rule_group_arn: NotRequired[str]
    rule_group_name: NotRequired[str]
    rule_group: NotRequired[RuleGroupDict]
    firewall_rule_group: NotRequired[FirewallRuleGroupDict]
    ips_rule_group: NotRequired[IpsRuleGroupDict]
    rules: NotRequired[str]
    type_: NotRequired[TypeStatefulOrStr]
    description: NotRequired[str]
    dry_run: NotRequired[bool]
    encryption_configuration: NotRequired[EncryptionConfigurationDict]
    source_metadata: NotRequired[SourceMetadataDict]
    analyze_rule_group: NotRequired[bool]
    summary_configuration: NotRequired[SummaryConfigurationDict]
