from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeFirewallPolicyV2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeFirewallPolicyV2Error:
    def map(self, status_code: int, content: bytes) -> DescribeFirewallPolicyV2ErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_firewall_policy_v2_error_mapper: Final[
    ErrorMapper[DescribeFirewallPolicyV2ErrorBody]
] = _DescribeFirewallPolicyV2Error()
