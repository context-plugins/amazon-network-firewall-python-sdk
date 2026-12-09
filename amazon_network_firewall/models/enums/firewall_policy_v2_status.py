from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FirewallPolicyV2Status(str, Enum):
    """The current status of the Next Generation policy. A policy must be in the ACTIVE state before you can use it in a
    firewall."""

    ACTIVE = "ACTIVE"
    DELETING = "DELETING"
    ERROR = "ERROR"
    UPDATING = "UPDATING"

    __str__ = str.__str__


FirewallPolicyV2StatusOrStr: TypeAlias = Annotated[
    FirewallPolicyV2Status | str, open_enum_validator(FirewallPolicyV2Status)
]
