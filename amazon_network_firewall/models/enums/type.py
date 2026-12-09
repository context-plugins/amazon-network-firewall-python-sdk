from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type(str, Enum):
    """The type of Amazon Web Services KMS key to use for encryption of your Network Firewall resources."""

    CUSTOMER_KMS = "CUSTOMER_KMS"
    AWS_OWNED_KMS_KEY = "AWS_OWNED_KMS_KEY"

    __str__ = str.__str__


TypeOrStr: TypeAlias = Annotated[Type | str, open_enum_validator(Type)]
