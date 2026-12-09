from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeStateless(str, Enum):
    """Indicates the type of the rule group. Valid values are: STATELESS - Stateless rules, for use in a Classic Network
    Firewall policy. STATEFUL - Stateful rules, for use in a Classic Network Firewall policy. FIREWALL - Firewall engine
    rules, for use in a Next Generation policy. IPS - IPS engine rules, for use in a Next Generation policy."""

    STATELESS = "STATELESS"
    STATEFUL = "STATEFUL"
    STATEFUL_DOMAIN = "STATEFUL_DOMAIN"
    FIREWALL = "FIREWALL"
    IPS = "IPS"

    __str__ = str.__str__


TypeStatelessOrStr: TypeAlias = Annotated[TypeStateless | str, open_enum_validator(TypeStateless)]
