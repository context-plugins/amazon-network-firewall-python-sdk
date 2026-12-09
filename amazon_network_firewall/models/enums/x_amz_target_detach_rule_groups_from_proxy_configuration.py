from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDetachRuleGroupsFromProxyConfiguration(str, Enum):
    NETWORK_FIREWALL_20201112_DETACH_RULE_GROUPS_FROM_PROXY_CONFIGURATION = "NetworkFirewall_20201112.DetachRuleGroupsFromProxyConfiguration"

    __str__ = str.__str__


XAmzTargetDetachRuleGroupsFromProxyConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetDetachRuleGroupsFromProxyConfiguration | str,
    open_enum_validator(XAmzTargetDetachRuleGroupsFromProxyConfiguration),
]
