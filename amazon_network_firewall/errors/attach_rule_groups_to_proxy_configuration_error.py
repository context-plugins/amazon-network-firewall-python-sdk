from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AttachRuleGroupsToProxyConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AttachRuleGroupsToProxyConfigurationError:
    def map(self, status_code: int, content: bytes) -> AttachRuleGroupsToProxyConfigurationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


attach_rule_groups_to_proxy_configuration_error_mapper: Final[
    ErrorMapper[AttachRuleGroupsToProxyConfigurationErrorBody]
] = _AttachRuleGroupsToProxyConfigurationError()
