from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AssociateAvailabilityZonesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AssociateAvailabilityZonesError:
    def map(self, status_code: int, content: bytes) -> AssociateAvailabilityZonesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


associate_availability_zones_error_mapper: Final[
    ErrorMapper[AssociateAvailabilityZonesErrorBody]
] = _AssociateAvailabilityZonesError()
