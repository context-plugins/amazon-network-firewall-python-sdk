from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDeleteContainerAssociationResponse(str, Enum):
    """The current status of the container association. After deletion is initiated, the status is DELETING."""

    ACTIVE = "ACTIVE"
    CREATING = "CREATING"
    DELETING = "DELETING"
    UPDATING = "UPDATING"

    __str__ = str.__str__


StatusDeleteContainerAssociationResponseOrStr: TypeAlias = Annotated[
    StatusDeleteContainerAssociationResponse | str, open_enum_validator(StatusDeleteContainerAssociationResponse)
]
