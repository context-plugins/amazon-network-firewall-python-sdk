from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateFirewallEncryptionConfiguration(str, Enum):
    NETWORK_FIREWALL_20201112_UPDATE_FIREWALL_ENCRYPTION_CONFIGURATION = "NetworkFirewall_20201112.UpdateFirewallEncryptionConfiguration"

    __str__ = str.__str__


XAmzTargetUpdateFirewallEncryptionConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateFirewallEncryptionConfiguration | str,
    open_enum_validator(XAmzTargetUpdateFirewallEncryptionConfiguration),
]
