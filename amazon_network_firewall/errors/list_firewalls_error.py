from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListFirewallsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListFirewallsError:
    def map(self, status_code: int, content: bytes) -> ListFirewallsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_firewalls_error_mapper: Final[ErrorMapper[ListFirewallsErrorBody]] = _ListFirewallsError()
