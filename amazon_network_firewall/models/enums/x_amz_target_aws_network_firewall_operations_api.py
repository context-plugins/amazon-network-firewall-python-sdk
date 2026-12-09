from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsNetworkFirewallOperationsApi(str, Enum):
    NETWORK_FIREWALL_20201112_ASSOCIATE_AVAILABILITY_ZONES = "NetworkFirewall_20201112.AssociateAvailabilityZones"

    __str__ = str.__str__


XAmzTargetAwsNetworkFirewallOperationsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsNetworkFirewallOperationsApi | str, open_enum_validator(XAmzTargetAwsNetworkFirewallOperationsApi)
]
