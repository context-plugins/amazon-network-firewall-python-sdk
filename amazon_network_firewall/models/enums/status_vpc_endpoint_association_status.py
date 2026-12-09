from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusVpcEndpointAssociationStatus(str, Enum):
    """The readiness of the configured firewall endpoint to handle network traffic."""

    PROVISIONING = "PROVISIONING"
    DELETING = "DELETING"
    READY = "READY"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusVpcEndpointAssociationStatusOrStr: TypeAlias = Annotated[
    StatusVpcEndpointAssociationStatus | str, open_enum_validator(StatusVpcEndpointAssociationStatus)
]
