from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTarget(str, Enum):
    NETWORK_FIREWALL_20201112_ASSOCIATE_FIREWALL_POLICY = "NetworkFirewall_20201112.AssociateFirewallPolicy"

    __str__ = str.__str__


XAmzTargetOrStr: TypeAlias = Annotated[XAmzTarget | str, open_enum_validator(XAmzTarget)]
