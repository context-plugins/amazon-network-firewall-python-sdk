from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateFirewallPolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateFirewallPolicyError:
    def map(self, status_code: int, content: bytes) -> UpdateFirewallPolicyErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_firewall_policy_error_mapper: Final[ErrorMapper[UpdateFirewallPolicyErrorBody]] = _UpdateFirewallPolicyError()
