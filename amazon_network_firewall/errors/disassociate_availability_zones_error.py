from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DisassociateAvailabilityZonesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DisassociateAvailabilityZonesError:
    def map(self, status_code: int, content: bytes) -> DisassociateAvailabilityZonesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


disassociate_availability_zones_error_mapper: Final[
    ErrorMapper[DisassociateAvailabilityZonesErrorBody]
] = _DisassociateAvailabilityZonesError()
