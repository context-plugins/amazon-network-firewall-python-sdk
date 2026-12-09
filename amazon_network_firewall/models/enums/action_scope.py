from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionScope(str, Enum):
    """The scope that controls how much of the matched traffic the action applies to. The valid scopes depend on the
    action: ACCEPT supports all four scopes, and DROP, REJECT, REJECT_DST, and REJECT_BOTH support only PACKET and FLOW.
    PACKET - The current packet only. HOOK - The current hook only. The firewall engine evaluates the connection again
    at the next hook. TX - The current transaction. The firewall engine continues to evaluate later transactions on the
    connection. FLOW - The entire connection. For an accept action, the connection skips the firewall engine's remaining
    hooks and advances to the"""

    FLOW = "FLOW"
    TX = "TX"
    HOOK = "HOOK"
    PACKET = "PACKET"

    __str__ = str.__str__


ActionScopeOrStr: TypeAlias = Annotated[ActionScope | str, open_enum_validator(ActionScope)]
