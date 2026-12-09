from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsNetworkFirewallContainerAssociationApi(str, Enum):
    """The current status of the container association. For a new container association, the status is CREATING."""

    ACTIVE = "ACTIVE"
    CREATING = "CREATING"
    DELETING = "DELETING"
    UPDATING = "UPDATING"

    __str__ = str.__str__


StatusAwsNetworkFirewallContainerAssociationApiOrStr: TypeAlias = Annotated[
    StatusAwsNetworkFirewallContainerAssociationApi | str,
    open_enum_validator(StatusAwsNetworkFirewallContainerAssociationApi),
]
