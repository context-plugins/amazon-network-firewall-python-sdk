from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateFirewallAnalysisSettingsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateFirewallAnalysisSettingsError:
    def map(self, status_code: int, content: bytes) -> UpdateFirewallAnalysisSettingsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_firewall_analysis_settings_error_mapper: Final[
    ErrorMapper[UpdateFirewallAnalysisSettingsErrorBody]
] = _UpdateFirewallAnalysisSettingsError()
