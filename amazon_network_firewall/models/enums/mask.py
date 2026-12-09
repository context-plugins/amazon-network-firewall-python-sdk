from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Mask(str, Enum):
    FIN = "FIN"
    SYN = "SYN"
    RST = "RST"
    PSH = "PSH"
    ACK = "ACK"
    URG = "URG"
    ECE = "ECE"
    CWR = "CWR"

    __str__ = str.__str__


MaskOrStr: TypeAlias = Annotated[Mask | str, open_enum_validator(Mask)]
