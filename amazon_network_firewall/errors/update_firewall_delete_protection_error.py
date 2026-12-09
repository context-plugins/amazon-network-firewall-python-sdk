from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateFirewallDeleteProtectionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateFirewallDeleteProtectionError:
    def map(self, status_code: int, content: bytes) -> UpdateFirewallDeleteProtectionErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_firewall_delete_protection_error_mapper: Final[
    ErrorMapper[UpdateFirewallDeleteProtectionErrorBody]
] = _UpdateFirewallDeleteProtectionError()
