from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListFirewallPoliciesV2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListFirewallPoliciesV2Error:
    def map(self, status_code: int, content: bytes) -> ListFirewallPoliciesV2ErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_firewall_policies_v2_error_mapper: Final[
    ErrorMapper[ListFirewallPoliciesV2ErrorBody]
] = _ListFirewallPoliciesV2Error()
