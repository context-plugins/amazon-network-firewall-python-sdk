from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeStateful(str, Enum):
    """Indicates the type of the rule group. Valid values are: STATELESS - Stateless rules, for use in a Classic Network
    Firewall policy. STATEFUL - Stateful rules, for use in a Classic Network Firewall policy. FIREWALL - Firewall engine
    rules, for use in a Next Generation policy. IPS - IPS engine rules, for use in a Next Generation policy. This
    setting is required for requests that do not include the RuleGroupARN."""

    STATELESS = "STATELESS"
    STATEFUL = "STATEFUL"
    STATEFUL_DOMAIN = "STATEFUL_DOMAIN"
    FIREWALL = "FIREWALL"
    IPS = "IPS"

    __str__ = str.__str__


TypeStatefulOrStr: TypeAlias = Annotated[TypeStateful | str, open_enum_validator(TypeStateful)]
