from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAttachRuleGroupsToProxyConfiguration(str, Enum):
    NETWORK_FIREWALL_20201112_ATTACH_RULE_GROUPS_TO_PROXY_CONFIGURATION = "NetworkFirewall_20201112.AttachRuleGroupsToProxyConfiguration"

    __str__ = str.__str__


XAmzTargetAttachRuleGroupsToProxyConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetAttachRuleGroupsToProxyConfiguration | str,
    open_enum_validator(XAmzTargetAttachRuleGroupsToProxyConfiguration),
]
