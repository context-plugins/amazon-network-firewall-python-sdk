from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_firewall_rule import ActionFirewallRuleOrStr
from .enums.action_scope import ActionScopeOrStr
from .enums.hook import HookOrStr
from .enums.protocol_firewall_rule import ProtocolFirewallRuleOrStr
from .rule_metadata import RuleMetadata, RuleMetadataDict
from .rule_option import RuleOption, RuleOptionDict


class FirewallRule(SdkBaseModel):
    action: ActionFirewallRuleOrStr = Field(alias="Action")
    """The action that the firewall engine takes on traffic that matches the rule. The firewall engine supports the
    following actions: ACCEPT - Allow the traffic. DROP - Block the traffic and discontinue inspection. REJECT - Block
    the traffic and send a TCP reset packet back to the client. REJECT_DST - Block the traffic and send a TCP reset
    packet to the destination. REJECT_BOTH - Block the traffic and send a TCP reset packet to both the client and the
    destination. You combine the action with an action scope, for example accept:flow. To send accepted traffic straight
    to its destination and skip the I"""

    action_scope: ActionScopeOrStr = Field(alias="ActionScope")
    """The scope that controls how much of the matched traffic the action applies to. The valid scopes depend on the
    action: ACCEPT supports all four scopes, and DROP, REJECT, REJECT_DST, and REJECT_BOTH support only PACKET and FLOW.
    PACKET - The current packet only. HOOK - The current hook only. The firewall engine evaluates the connection again
    at the next hook. TX - The current transaction. The firewall engine continues to evaluate later transactions on the
    connection. FLOW - The entire connection. For an accept action, the connection skips the firewall engine's remaining
    hooks and advances to the"""

    hook: HookOrStr = Field(alias="Hook")
    """The connection-state hook at which the firewall engine evaluates the rule. The hook encodes both the protocol and
    the connection state, for example a TCP hook or a TLS client_hello hook. For the hooks that the firewall engine
    supports and how they map to the connection lifecycle, see Rule groups for a firewall using a Next Generation policy
    in the Network Firewall Developer Guide and the Suricata firewall mode documentation."""

    protocol: ProtocolFirewallRuleOrStr = Field(alias="Protocol")
    """The protocol of the rule's hook. The protocol is derived from the hook and must match the hook's protocol prefix.
    Network Firewall rejects a rule whose protocol doesn't match its hook."""

    source_ips: Optional[str] = Field(default=UNSET, alias="SourceIPs")
    """The source IP addresses and address ranges to inspect for, in CIDR notation. A firewall rule always compiles to a
    forward-direction rule, so you express inbound compared to outbound traffic through the source and destination
    addresses."""

    dest_ips: Optional[str] = Field(default=UNSET, alias="DestIPs")
    """The destination IP addresses and address ranges to inspect for, in CIDR notation. A firewall rule always compiles
    to a forward-direction rule, so you express inbound compared to outbound traffic through the source and destination
    addresses."""

    source_ports: Optional[str] = Field(default=UNSET, alias="SourcePorts")
    """The source ports to inspect for."""

    dest_ports: Optional[str] = Field(default=UNSET, alias="DestPorts")
    """The destination ports to inspect for."""

    rule_options: Optional[list[RuleOption]] = Field(default=UNSET, alias="RuleOptions")
    """Additional options for the rule. These are the Suricata RuleOptions settings, such as the signature ID (sid) and
    match keywords."""

    accept_prior_hooks: Optional[bool] = Field(default=UNSET, alias="AcceptPriorHooks")
    """Whether Network Firewall automatically accepts the earlier application-layer hooks that a connection must pass to
    reach this rule's hook. Because the firewall engine is drop by default, accepting prior hooks lets you author a
    single rule for the hook you care about, instead of also authoring a rule for each earlier hook. This setting
    accepts the earlier application-layer hooks only; it doesn't accept the TCP layer. For more information, see Rule
    groups for a firewall using a Next Generation policy in the Network Firewall Developer Guide."""

    alert_enabled: Optional[bool] = Field(default=UNSET, alias="AlertEnabled")
    """Specifies whether the rule also generates an alert log for the traffic that it matches. Turning on alerting adds
    a secondary alert action to the rule, so that Network Firewall logs the match in addition to taking the rule's
    primary action."""

    bypass_ips_enabled: Optional[bool] = Field(default=UNSET, alias="BypassIPSEnabled")
    """Specifies whether an accepted connection bypasses the IPS engine. By default, traffic that the firewall engine
    accepts advances to the IPS engine for threat inspection. When you turn on this setting for an accept rule, the
    accepted traffic goes straight to its destination without IPS inspection. You can set the bypass only on accept
    rules, and it uses the same scope as the rule's accept action; only the flow and packet scopes support a bypass. For
    more information, see Rule groups for a firewall using a Next Generation policy in the Network Firewall Developer
    Guide."""

    rule_metadata: Optional[RuleMetadata] = Field(default=UNSET, alias="RuleMetadata")


class FirewallRuleDict(TypedDict):
    action: ActionFirewallRuleOrStr
    action_scope: ActionScopeOrStr
    hook: HookOrStr
    protocol: ProtocolFirewallRuleOrStr
    source_ips: NotRequired[str]
    dest_ips: NotRequired[str]
    source_ports: NotRequired[str]
    dest_ports: NotRequired[str]
    rule_options: NotRequired[list[RuleOptionDict]]
    accept_prior_hooks: NotRequired[bool]
    alert_enabled: NotRequired[bool]
    bypass_ips_enabled: NotRequired[bool]
    rule_metadata: NotRequired[RuleMetadataDict]
