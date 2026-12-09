from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionAwsNetworkFirewallProxyRuleApi(str, Enum):
    """Action to take."""

    ALLOW = "ALLOW"
    DENY = "DENY"
    ALERT = "ALERT"

    __str__ = str.__str__


ActionAwsNetworkFirewallProxyRuleApiOrStr: TypeAlias = Annotated[
    ActionAwsNetworkFirewallProxyRuleApi | str, open_enum_validator(ActionAwsNetworkFirewallProxyRuleApi)
]
