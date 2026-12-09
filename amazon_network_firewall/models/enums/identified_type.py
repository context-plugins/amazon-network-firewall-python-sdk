from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IdentifiedType(str, Enum):
    """The types of rule configurations that Network Firewall analyzes your rule groups for. Network Firewall analyzes
    stateless rule groups for the following types of rule configurations: STATELESS_RULE_FORWARDING_ASYMMETRICALLY
    Cause: One or more stateless rules with the action pass or forward are forwarding traffic asymmetrically.
    Specifically, the rule's set of source IP addresses or their associated port numbers, don't match the set of
    destination IP addresses or their associated port numbers. To mitigate: Make sure that there's an existing return
    path. For example, if the rule allows traffic fr"""

    STATELESS_RULE_FORWARDING_ASYMMETRICALLY = "STATELESS_RULE_FORWARDING_ASYMMETRICALLY"
    STATELESS_RULE_CONTAINS_TCP_FLAGS = "STATELESS_RULE_CONTAINS_TCP_FLAGS"

    __str__ = str.__str__


IdentifiedTypeOrStr: TypeAlias = Annotated[IdentifiedType | str, open_enum_validator(IdentifiedType)]
