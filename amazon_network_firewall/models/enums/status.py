from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status(str, Enum):
    """The current status of the firewall endpoint instantiation in the subnet. When this value is READY, the endpoint
    is available to handle network traffic. Otherwise, this value reflects its state, for example CREATING or
    DELETING."""

    CREATING = "CREATING"
    DELETING = "DELETING"
    FAILED = "FAILED"
    ERROR = "ERROR"
    SCALING = "SCALING"
    READY = "READY"

    __str__ = str.__str__


StatusOrStr: TypeAlias = Annotated[Status | str, open_enum_validator(Status)]
