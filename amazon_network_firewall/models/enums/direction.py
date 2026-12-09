from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Direction(str, Enum):
    """The direction of traffic flow to inspect. If set to ANY, the inspection matches bidirectional traffic, both from
    the source to the destination and from the destination to the source. If set to FORWARD, the inspection only matches
    traffic going from the source to the destination."""

    FORWARD = "FORWARD"
    ANY = "ANY"

    __str__ = str.__str__


DirectionOrStr: TypeAlias = Annotated[Direction | str, open_enum_validator(Direction)]
