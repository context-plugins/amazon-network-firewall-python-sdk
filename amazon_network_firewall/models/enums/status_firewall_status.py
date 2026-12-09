from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusFirewallStatus(str, Enum):
    """The readiness of the configured firewall to handle network traffic across all of the Availability Zones where you
    have it configured. This setting is READY only when the ConfigurationSyncStateSummary value is IN_SYNC and the
    Attachment Status values for all of the configured subnets are READY."""

    PROVISIONING = "PROVISIONING"
    DELETING = "DELETING"
    READY = "READY"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusFirewallStatusOrStr: TypeAlias = Annotated[StatusFirewallStatus | str, open_enum_validator(StatusFirewallStatus)]
