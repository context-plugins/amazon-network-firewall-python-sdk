from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteFirewallPolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteFirewallPolicyError:
    def map(self, status_code: int, content: bytes) -> DeleteFirewallPolicyErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_firewall_policy_error_mapper: Final[ErrorMapper[DeleteFirewallPolicyErrorBody]] = _DeleteFirewallPolicyError()
