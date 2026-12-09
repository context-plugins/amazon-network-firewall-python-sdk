from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProxyState(str, Enum):
    """Current attachment/detachment status of the Proxy."""

    ATTACHING = "ATTACHING"
    ATTACHED = "ATTACHED"
    DETACHING = "DETACHING"
    DETACHED = "DETACHED"
    ATTACH_FAILED = "ATTACH_FAILED"
    DETACH_FAILED = "DETACH_FAILED"

    __str__ = str.__str__


ProxyStateOrStr: TypeAlias = Annotated[ProxyState | str, open_enum_validator(ProxyState)]
