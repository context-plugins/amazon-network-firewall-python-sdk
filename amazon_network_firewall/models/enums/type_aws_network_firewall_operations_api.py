from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAwsNetworkFirewallOperationsApi(str, Enum):
    """The type of rule group you want a summary for. This is a required field. Valid value: STATEFUL Note that
    STATELESS exists but is not currently supported. If you provide STATELESS, an exception is returned."""

    STATELESS = "STATELESS"
    STATEFUL = "STATEFUL"
    STATEFUL_DOMAIN = "STATEFUL_DOMAIN"
    FIREWALL = "FIREWALL"
    IPS = "IPS"

    __str__ = str.__str__


TypeAwsNetworkFirewallOperationsApiOrStr: TypeAlias = Annotated[
    TypeAwsNetworkFirewallOperationsApi | str, open_enum_validator(TypeAwsNetworkFirewallOperationsApi)
]
