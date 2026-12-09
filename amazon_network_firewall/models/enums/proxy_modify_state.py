from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProxyModifyState(str, Enum):
    """Current modification status of the Proxy."""

    MODIFYING = "MODIFYING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"

    __str__ = str.__str__


ProxyModifyStateOrStr: TypeAlias = Annotated[ProxyModifyState | str, open_enum_validator(ProxyModifyState)]
