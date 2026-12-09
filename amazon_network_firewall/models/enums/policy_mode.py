from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PolicyMode(str, Enum):
    """Indicates whether the policy's engines enforce their verdicts or only report them. In ENFORCE mode, the firewall
    engine and IPS engine apply their verdicts to traffic. In MONITOR mode, the engines evaluate traffic and generate
    logs and metrics, but don't block traffic, so you can observe how a policy would behave before you enforce it. For
    more information, see Next Generation policies in the Network Firewall Developer Guide."""

    ENFORCE = "ENFORCE"
    MONITOR = "MONITOR"

    __str__ = str.__str__


PolicyModeOrStr: TypeAlias = Annotated[PolicyMode | str, open_enum_validator(PolicyMode)]
