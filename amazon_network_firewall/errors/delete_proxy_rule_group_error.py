from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteProxyRuleGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteProxyRuleGroupError:
    def map(self, status_code: int, content: bytes) -> DeleteProxyRuleGroupErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_proxy_rule_group_error_mapper: Final[ErrorMapper[DeleteProxyRuleGroupErrorBody]] = _DeleteProxyRuleGroupError()
