from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RuleGroupRequestPhase(str, Enum):
    """Evaluation points in the traffic flow where rules are applied. There are three phases in a traffic where the rule
    match is applied."""

    PRE_DNS = "PRE_DNS"
    PRE_REQ = "PRE_REQ"
    POST_RES = "POST_RES"

    __str__ = str.__str__


RuleGroupRequestPhaseOrStr: TypeAlias = Annotated[
    RuleGroupRequestPhase | str, open_enum_validator(RuleGroupRequestPhase)
]
