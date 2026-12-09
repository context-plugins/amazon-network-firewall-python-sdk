from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeRuleGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeRuleGroupError:
    def map(self, status_code: int, content: bytes) -> DescribeRuleGroupErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_rule_group_error_mapper: Final[ErrorMapper[DescribeRuleGroupErrorBody]] = _DescribeRuleGroupError()
