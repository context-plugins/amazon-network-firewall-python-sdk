from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateAvailabilityZoneChangeProtectionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateAvailabilityZoneChangeProtectionError:
    def map(self, status_code: int, content: bytes) -> UpdateAvailabilityZoneChangeProtectionErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_availability_zone_change_protection_error_mapper: Final[
    ErrorMapper[UpdateAvailabilityZoneChangeProtectionErrorBody]
] = _UpdateAvailabilityZoneChangeProtectionError()
