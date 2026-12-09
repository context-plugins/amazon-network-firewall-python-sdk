from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Scope(str, Enum):
    """The scope of the request. The default setting of ACCOUNT or a setting of NULL returns all of the rule groups in
    your account. A setting of MANAGED returns all available managed rule groups."""

    MANAGED = "MANAGED"
    ACCOUNT = "ACCOUNT"

    __str__ = str.__str__


ScopeOrStr: TypeAlias = Annotated[Scope | str, open_enum_validator(Scope)]
