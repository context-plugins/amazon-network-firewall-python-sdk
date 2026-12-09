from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ManagedType(str, Enum):
    """Indicates the general category of the Amazon Web Services managed rule group."""

    AWS_MANAGED_THREAT_SIGNATURES = "AWS_MANAGED_THREAT_SIGNATURES"
    AWS_MANAGED_DOMAIN_LISTS = "AWS_MANAGED_DOMAIN_LISTS"
    ACTIVE_THREAT_DEFENSE = "ACTIVE_THREAT_DEFENSE"
    PARTNER_MANAGED = "PARTNER_MANAGED"

    __str__ = str.__str__


ManagedTypeOrStr: TypeAlias = Annotated[ManagedType | str, open_enum_validator(ManagedType)]
