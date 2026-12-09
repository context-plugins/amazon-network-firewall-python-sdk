from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateFirewallPolicyV2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateFirewallPolicyV2Error:
    def map(self, status_code: int, content: bytes) -> UpdateFirewallPolicyV2ErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_firewall_policy_v2_error_mapper: Final[
    ErrorMapper[UpdateFirewallPolicyV2ErrorBody]
] = _UpdateFirewallPolicyV2Error()
