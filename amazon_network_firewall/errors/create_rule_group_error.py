from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateRuleGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateRuleGroupError:
    def map(self, status_code: int, content: bytes) -> CreateRuleGroupErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_rule_group_error_mapper: Final[ErrorMapper[CreateRuleGroupErrorBody]] = _CreateRuleGroupError()
