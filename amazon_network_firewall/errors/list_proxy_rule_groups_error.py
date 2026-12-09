from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListProxyRuleGroupsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListProxyRuleGroupsError:
    def map(self, status_code: int, content: bytes) -> ListProxyRuleGroupsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_proxy_rule_groups_error_mapper: Final[ErrorMapper[ListProxyRuleGroupsErrorBody]] = _ListProxyRuleGroupsError()
