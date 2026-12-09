from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeFirewallErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeFirewallError:
    def map(self, status_code: int, content: bytes) -> DescribeFirewallErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_firewall_error_mapper: Final[ErrorMapper[DescribeFirewallErrorBody]] = _DescribeFirewallError()
