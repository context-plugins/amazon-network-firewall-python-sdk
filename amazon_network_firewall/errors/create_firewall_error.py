from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateFirewallErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateFirewallError:
    def map(self, status_code: int, content: bytes) -> CreateFirewallErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_firewall_error_mapper: Final[ErrorMapper[CreateFirewallErrorBody]] = _CreateFirewallError()
