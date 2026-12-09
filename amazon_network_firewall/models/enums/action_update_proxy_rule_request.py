from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionUpdateProxyRuleRequest(str, Enum):
    """Depending on the match action, the proxy either stops the evaluation (if the action is terminal - allow or deny),
    or continues it (if the action is alert) until it matches a rule with a terminal action."""

    ALLOW = "ALLOW"
    DENY = "DENY"
    ALERT = "ALERT"

    __str__ = str.__str__


ActionUpdateProxyRuleRequestOrStr: TypeAlias = Annotated[
    ActionUpdateProxyRuleRequest | str, open_enum_validator(ActionUpdateProxyRuleRequest)
]
