from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Action(str, Enum):
    """The action that changes the rule group from DROP to ALERT. This only applies to managed rule groups."""

    DROP_TO_ALERT = "DROP_TO_ALERT"

    __str__ = str.__str__


ActionOrStr: TypeAlias = Annotated[Action | str, open_enum_validator(Action)]
