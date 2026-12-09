from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeListenerProperty(str, Enum):
    """Selection of HTTP or HTTPS traffic."""

    HTTP = "HTTP"
    HTTPS = "HTTPS"

    __str__ = str.__str__


TypeListenerPropertyOrStr: TypeAlias = Annotated[TypeListenerProperty | str, open_enum_validator(TypeListenerProperty)]
