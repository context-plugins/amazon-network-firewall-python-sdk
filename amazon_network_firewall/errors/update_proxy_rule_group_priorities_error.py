from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateProxyRuleGroupPrioritiesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateProxyRuleGroupPrioritiesError:
    def map(self, status_code: int, content: bytes) -> UpdateProxyRuleGroupPrioritiesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_proxy_rule_group_priorities_error_mapper: Final[
    ErrorMapper[UpdateProxyRuleGroupPrioritiesErrorBody]
] = _UpdateProxyRuleGroupPrioritiesError()
