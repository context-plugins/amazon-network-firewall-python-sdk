from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PreDns(str, Enum):
    """Before domain resolution."""

    ALLOW = "ALLOW"
    DENY = "DENY"
    ALERT = "ALERT"

    __str__ = str.__str__


PreDnsOrStr: TypeAlias = Annotated[PreDns | str, open_enum_validator(PreDns)]
