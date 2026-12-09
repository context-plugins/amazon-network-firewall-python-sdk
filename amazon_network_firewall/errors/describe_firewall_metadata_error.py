from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeFirewallMetadataErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeFirewallMetadataError:
    def map(self, status_code: int, content: bytes) -> DescribeFirewallMetadataErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_firewall_metadata_error_mapper: Final[
    ErrorMapper[DescribeFirewallMetadataErrorBody]
] = _DescribeFirewallMetadataError()
