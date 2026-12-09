from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeRuleGroupMetadataErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeRuleGroupMetadataError:
    def map(self, status_code: int, content: bytes) -> DescribeRuleGroupMetadataErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_rule_group_metadata_error_mapper: Final[
    ErrorMapper[DescribeRuleGroupMetadataErrorBody]
] = _DescribeRuleGroupMetadataError()
