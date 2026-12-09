from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PreRequest(str, Enum):
    """After DNS, before request."""

    ALLOW = "ALLOW"
    DENY = "DENY"
    ALERT = "ALERT"

    __str__ = str.__str__


PreRequestOrStr: TypeAlias = Annotated[PreRequest | str, open_enum_validator(PreRequest)]
