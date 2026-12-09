from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteContainerAssociationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteContainerAssociationError:
    def map(self, status_code: int, content: bytes) -> DeleteContainerAssociationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_container_association_error_mapper: Final[
    ErrorMapper[DeleteContainerAssociationErrorBody]
] = _DeleteContainerAssociationError()
