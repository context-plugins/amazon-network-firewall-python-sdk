from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RuleOutputFormatAwsNetworkFirewallFirewallPolicyV2Api(str, Enum):
    """The format in which to return the rules of any firewall engine rule groups that are embedded in the policy.
    Specify FIREWALL_RULES for structured FirewallRule objects or RULES_STRING for a Suricata-compatible firewall-mode
    rule string. If you don't specify a format, Network Firewall returns each embedded rule group in the format you
    provided it in. Referenced rule groups aren't affected."""

    FIREWALL_RULES = "FIREWALL_RULES"
    RULES_STRING = "RULES_STRING"

    __str__ = str.__str__


RuleOutputFormatAwsNetworkFirewallFirewallPolicyV2ApiOrStr: TypeAlias = Annotated[
    RuleOutputFormatAwsNetworkFirewallFirewallPolicyV2Api | str,
    open_enum_validator(RuleOutputFormatAwsNetworkFirewallFirewallPolicyV2Api),
]
