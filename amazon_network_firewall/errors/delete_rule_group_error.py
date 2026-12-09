from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteRuleGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteRuleGroupError:
    def map(self, status_code: int, content: bytes) -> DeleteRuleGroupErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_rule_group_error_mapper: Final[ErrorMapper[DeleteRuleGroupErrorBody]] = _DeleteRuleGroupError()
