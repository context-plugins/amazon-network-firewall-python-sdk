from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateFirewallDescriptionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateFirewallDescriptionError:
    def map(self, status_code: int, content: bytes) -> UpdateFirewallDescriptionErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_firewall_description_error_mapper: Final[
    ErrorMapper[UpdateFirewallDescriptionErrorBody]
] = _UpdateFirewallDescriptionError()
