from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RuleGroupStatus(str, Enum):
    """Detailed information about the current status of a rule group."""

    ACTIVE = "ACTIVE"
    DELETING = "DELETING"
    ERROR = "ERROR"
    UPDATING = "UPDATING"

    __str__ = str.__str__


RuleGroupStatusOrStr: TypeAlias = Annotated[RuleGroupStatus | str, open_enum_validator(RuleGroupStatus)]
