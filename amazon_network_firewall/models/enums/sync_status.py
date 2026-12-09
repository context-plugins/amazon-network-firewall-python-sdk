from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SyncStatus(str, Enum):
    """Indicates whether this object is in sync with the version indicated in the update token."""

    PENDING = "PENDING"
    IN_SYNC = "IN_SYNC"
    CAPACITY_CONSTRAINED = "CAPACITY_CONSTRAINED"
    NOT_SUBSCRIBED = "NOT_SUBSCRIBED"
    DEPRECATED = "DEPRECATED"

    __str__ = str.__str__


SyncStatusOrStr: TypeAlias = Annotated[SyncStatus | str, open_enum_validator(SyncStatus)]
