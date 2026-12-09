from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GeneratedRulesType(str, Enum):
    """Whether you want to apply allow, reject, alert, or drop behavior to the domains in your target list. When logging
    is enabled and you choose Alert, traffic that matches the domain specifications generates an alert in the firewall's
    logs. Then, traffic either passes, is rejected, or drops based on other rules in the firewall policy."""

    ALLOWLIST = "ALLOWLIST"
    DENYLIST = "DENYLIST"
    REJECTLIST = "REJECTLIST"
    ALERTLIST = "ALERTLIST"

    __str__ = str.__str__


GeneratedRulesTypeOrStr: TypeAlias = Annotated[GeneratedRulesType | str, open_enum_validator(GeneratedRulesType)]
