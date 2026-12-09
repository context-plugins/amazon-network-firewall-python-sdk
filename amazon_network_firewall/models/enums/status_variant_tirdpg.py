from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusVariantTirdpg(str, Enum):
    """The current status of the container association."""

    ACTIVE = "ACTIVE"
    CREATING = "CREATING"
    DELETING = "DELETING"
    UPDATING = "UPDATING"

    __str__ = str.__str__


StatusVariantTirdpgOrStr: TypeAlias = Annotated[StatusVariantTirdpg | str, open_enum_validator(StatusVariantTirdpg)]
