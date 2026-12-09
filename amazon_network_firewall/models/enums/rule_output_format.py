from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RuleOutputFormat(str, Enum):
    """For a firewall engine rule group, the format in which to return the rules. Specify one of the following values:
    FIREWALL_RULES - Returns the rules as structured FirewallRule objects. RULES_STRING - Returns the rules as a
    Suricata-compatible firewall-mode rule string. If you don't specify a format, Network Firewall returns the rules in
    the format you provided them in. This setting applies only to FIREWALL and IPS rule groups; IPS engine rule groups
    support only RULES_STRING."""

    FIREWALL_RULES = "FIREWALL_RULES"
    RULES_STRING = "RULES_STRING"

    __str__ = str.__str__


RuleOutputFormatOrStr: TypeAlias = Annotated[RuleOutputFormat | str, open_enum_validator(RuleOutputFormat)]
