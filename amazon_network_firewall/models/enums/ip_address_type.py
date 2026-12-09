from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IpAddressType(str, Enum):
    """The subnet's IP address type. You can't change the IP address type after you create the subnet."""

    DUALSTACK = "DUALSTACK"
    IPV4 = "IPV4"
    IPV6 = "IPV6"

    __str__ = str.__str__


IpAddressTypeOrStr: TypeAlias = Annotated[IpAddressType | str, open_enum_validator(IpAddressType)]
