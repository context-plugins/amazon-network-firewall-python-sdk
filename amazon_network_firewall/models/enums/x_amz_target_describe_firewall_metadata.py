from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeFirewallMetadata(str, Enum):
    NETWORK_FIREWALL_20201112_DESCRIBE_FIREWALL_METADATA = "NetworkFirewall_20201112.DescribeFirewallMetadata"

    __str__ = str.__str__


XAmzTargetDescribeFirewallMetadataOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeFirewallMetadata | str, open_enum_validator(XAmzTargetDescribeFirewallMetadata)
]
