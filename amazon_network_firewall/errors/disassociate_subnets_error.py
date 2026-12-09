from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DisassociateSubnetsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DisassociateSubnetsError:
    def map(self, status_code: int, content: bytes) -> DisassociateSubnetsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


disassociate_subnets_error_mapper: Final[ErrorMapper[DisassociateSubnetsErrorBody]] = _DisassociateSubnetsError()
