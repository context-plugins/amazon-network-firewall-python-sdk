from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeProxyRuleErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeProxyRuleError:
    def map(self, status_code: int, content: bytes) -> DescribeProxyRuleErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_proxy_rule_error_mapper: Final[ErrorMapper[DescribeProxyRuleErrorBody]] = _DescribeProxyRuleError()
