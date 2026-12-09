from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateContainerAssociationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateContainerAssociationError:
    def map(self, status_code: int, content: bytes) -> CreateContainerAssociationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_container_association_error_mapper: Final[
    ErrorMapper[CreateContainerAssociationErrorBody]
] = _CreateContainerAssociationError()
