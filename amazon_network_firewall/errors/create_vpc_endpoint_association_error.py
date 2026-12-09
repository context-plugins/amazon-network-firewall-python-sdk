from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateVpcEndpointAssociationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateVpcEndpointAssociationError:
    def map(self, status_code: int, content: bytes) -> CreateVpcEndpointAssociationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_vpc_endpoint_association_error_mapper: Final[
    ErrorMapper[CreateVpcEndpointAssociationErrorBody]
] = _CreateVpcEndpointAssociationError()
