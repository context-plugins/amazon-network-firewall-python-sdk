from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PostResponse(str, Enum):
    """After receiving response."""

    ALLOW = "ALLOW"
    DENY = "DENY"
    ALERT = "ALERT"

    __str__ = str.__str__


PostResponseOrStr: TypeAlias = Annotated[PostResponse | str, open_enum_validator(PostResponse)]
