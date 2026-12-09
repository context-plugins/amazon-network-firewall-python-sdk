from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListRuleGroupsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListRuleGroupsError:
    def map(self, status_code: int, content: bytes) -> ListRuleGroupsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_rule_groups_error_mapper: Final[ErrorMapper[ListRuleGroupsErrorBody]] = _ListRuleGroupsError()
