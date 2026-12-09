from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateFirewallEncryptionConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateFirewallEncryptionConfigurationError:
    def map(self, status_code: int, content: bytes) -> UpdateFirewallEncryptionConfigurationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_firewall_encryption_configuration_error_mapper: Final[
    ErrorMapper[UpdateFirewallEncryptionConfigurationErrorBody]
] = _UpdateFirewallEncryptionConfigurationError()
