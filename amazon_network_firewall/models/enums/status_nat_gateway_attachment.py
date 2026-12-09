from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusNatGatewayAttachment(str, Enum):
    """The current status of the NAT gateway attachment. When this value is READY, the attachment is available to proxy
    traffic. Otherwise, this value reflects its state, for example CREATING or DELETING."""

    CREATING = "CREATING"
    READY = "READY"
    UPDATING = "UPDATING"
    FAILED = "FAILED"
    DELETING = "DELETING"

    __str__ = str.__str__


StatusNatGatewayAttachmentOrStr: TypeAlias = Annotated[
    StatusNatGatewayAttachment | str, open_enum_validator(StatusNatGatewayAttachment)
]
