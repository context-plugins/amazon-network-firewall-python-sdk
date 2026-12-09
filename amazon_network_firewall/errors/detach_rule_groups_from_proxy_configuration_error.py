from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DetachRuleGroupsFromProxyConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DetachRuleGroupsFromProxyConfigurationError:
    def map(self, status_code: int, content: bytes) -> DetachRuleGroupsFromProxyConfigurationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


detach_rule_groups_from_proxy_configuration_error_mapper: Final[
    ErrorMapper[DetachRuleGroupsFromProxyConfigurationErrorBody]
] = _DetachRuleGroupsFromProxyConfigurationError()
