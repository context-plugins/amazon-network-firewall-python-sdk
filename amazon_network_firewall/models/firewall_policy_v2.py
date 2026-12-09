from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.firewall_default_action import FirewallDefaultActionOrStr
from .enums.policy_mode import PolicyModeOrStr
from .firewall_rule_group_entry import FirewallRuleGroupEntry, FirewallRuleGroupEntryDict
from .ips_rule_group_entry import IpsRuleGroupEntry, IpsRuleGroupEntryDict
from .policy_variables import PolicyVariables, PolicyVariablesDict
from .route53_resolved_ip_validation import Route53ResolvedIpValidation, Route53ResolvedIpValidationDict
from .stateful_engine_options_v2 import StatefulEngineOptionsV2, StatefulEngineOptionsV2Dict


class FirewallPolicyV2(SdkBaseModel):
    firewall_rule_group_entries: Optional[list[FirewallRuleGroupEntry]] = Field(
        default=UNSET, alias="FirewallRuleGroupEntries"
    )
    """The firewall section of the policy—the rule groups that the firewall engine evaluates. Each entry references an
    existing firewall engine rule group or embeds a rule group directly in the policy, and each entry has a unique
    priority that sets its evaluation order within the section."""

    ips_rule_group_entries: Optional[list[IpsRuleGroupEntry]] = Field(default=UNSET, alias="IpsRuleGroupEntries")
    """The IPS section of the policy—the rule groups that the IPS engine evaluates. Each entry references an existing
    IPS engine rule group or embeds a rule group directly in the policy. IPS section entries don't use a priority."""

    policy_mode: Optional[PolicyModeOrStr] = Field(default=UNSET, alias="PolicyMode")
    """Indicates whether the policy's engines enforce their verdicts or only report them. In ENFORCE mode, the firewall
    engine and IPS engine apply their verdicts to traffic. In MONITOR mode, the engines evaluate traffic and generate
    logs and metrics, but don't block traffic, so you can observe how a policy would behave before you enforce it. For
    more information, see Next Generation policies in the Network Firewall Developer Guide."""

    firewall_default_action: Optional[FirewallDefaultActionOrStr] = Field(default=UNSET, alias="FirewallDefaultAction")
    """The action that the firewall engine takes on traffic that doesn't match any firewall engine rule at a hook. The
    firewall engine is drop by default. You can set the default action to one of the following: DROP - Block the
    traffic. ACCEPT - Allow the traffic. REJECT - Block the traffic and send a TCP reset packet back to the client.
    ALERT - Allow the traffic and generate an alert log for the traffic that reaches the default action at every hook.
    This is distinct from setting the policy mode to MONITOR. For more information, see Next Generation policies in the
    Network Firewall Developer Guide."""

    stateful_engine_options: Optional[StatefulEngineOptionsV2] = Field(default=UNSET, alias="StatefulEngineOptions")
    tls_inspection_configuration_arn: Optional[str] = Field(default=UNSET, alias="TLSInspectionConfigurationArn")
    """The Amazon Resource Name (ARN) of the TLS inspection configuration to use to decrypt traffic for inspection. Next
    Generation policies support session holding only. For more information, see Inspecting SSL/TLS traffic with TLS
    inspection configurations in the Network Firewall Developer Guide."""

    policy_variables: Optional[PolicyVariables] = Field(default=UNSET, alias="PolicyVariables")
    route53_resolved_ip_validation: Optional[Route53ResolvedIpValidation] = Field(
        default=UNSET, alias="Route53ResolvedIPValidation"
    )


class FirewallPolicyV2Dict(TypedDict):
    firewall_rule_group_entries: NotRequired[list[FirewallRuleGroupEntryDict]]
    ips_rule_group_entries: NotRequired[list[IpsRuleGroupEntryDict]]
    policy_mode: NotRequired[PolicyModeOrStr]
    firewall_default_action: NotRequired[FirewallDefaultActionOrStr]
    stateful_engine_options: NotRequired[StatefulEngineOptionsV2Dict]
    tls_inspection_configuration_arn: NotRequired[str]
    policy_variables: NotRequired[PolicyVariablesDict]
    route53_resolved_ip_validation: NotRequired[Route53ResolvedIpValidationDict]
