from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeListRuleGroupsRequest(str, Enum):
    """Indicates whether the rule group is stateless or stateful. If the rule group is stateless, it contains stateless
    rules. If it is stateful, it contains stateful rules."""

    STATELESS = "STATELESS"
    STATEFUL = "STATEFUL"
    STATEFUL_DOMAIN = "STATEFUL_DOMAIN"
    FIREWALL = "FIREWALL"
    IPS = "IPS"

    __str__ = str.__str__


TypeListRuleGroupsRequestOrStr: TypeAlias = Annotated[
    TypeListRuleGroupsRequest | str, open_enum_validator(TypeListRuleGroupsRequest)
]
