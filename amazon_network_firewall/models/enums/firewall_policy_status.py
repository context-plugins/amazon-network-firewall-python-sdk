from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FirewallPolicyStatus(str, Enum):
    """The current status of the firewall policy. You can retrieve this for a firewall policy by calling
    DescribeFirewallPolicy and providing the firewall policy's name or ARN."""

    ACTIVE = "ACTIVE"
    DELETING = "DELETING"
    ERROR = "ERROR"
    UPDATING = "UPDATING"

    __str__ = str.__str__


FirewallPolicyStatusOrStr: TypeAlias = Annotated[FirewallPolicyStatus | str, open_enum_validator(FirewallPolicyStatus)]
